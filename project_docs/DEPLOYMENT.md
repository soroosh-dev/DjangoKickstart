# Deployment Guide

This guide provides instructions for deploying the Django application to production environments.

## Prerequisites

- Python 3.8+
- PostgreSQL / MySQL (or your preferred database)
- Redis (for caching and task queues, if needed)
- Nginx (as a reverse proxy)
- Gunicorn / uWSGI (as an application server)
- Domain name with SSL certificate (recommended)

## 1. Server Setup

### 1.1 Update System Packages

```bash
sudo apt update
sudo apt upgrade -y
```

### 1.2 Install Required System Packages

```bash
sudo apt install -y \
    python3-pip \
    python3-dev \
    libpq-dev \
    postgresql \
    postgresql-contrib \
    nginx \
    curl \
    git \
    supervisor \
    redis-server
```

## 2. Database Setup

### 2.1 Create Database and User

```sql
CREATE DATABASE yourdbname;
CREATE USER yourdbuser WITH PASSWORD 'yourpassword';
ALTER ROLE yourdbuser SET client_encoding TO 'utf8';
ALTER ROLE yourdbuser SET default_transaction_isolation TO 'read committed';
ALTER ROLE yourdbuser SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE yourdbname TO yourdbuser;
```

## 3. Application Setup

### 3.1 Clone the Repository

```bash
mkdir -p /var/www/yourproject
cd /var/www/yourproject
git clone <repository-url> .
```

### 3.2 Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3.3 Install Dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3.4 Configure Environment Variables

```bash
cp .env_example .env
nano .env  # Edit with your production settings
```

### 3.5 Run Migrations

```bash
python manage.py migrate
```

### 3.6 Collect Static Files

```bash
python manage.py collectstatic --noinput
```

## 4. Gunicorn Setup

### 4.1 Install Gunicorn

```bash
pip install gunicorn
```

### 4.2 Create Gunicorn Service

Create `/etc/systemd/system/gunicorn.service`:

```ini
[Unit]
Description=gunicorn daemon
After=network.target

[Service]
User=youruser
Group=www-data
WorkingDirectory=/var/www/yourproject
ExecStart=/var/www/yourproject/venv/bin/gunicorn \
    --access-logfile - \
    --workers 3 \
    --bind unix:/run/gunicorn.sock \
    config.wsgi:application

[Install]
WantedBy=multi-user.target
```

### 4.3 Start and Enable Gunicorn

```bash
sudo systemctl start gunicorn
sudo systemctl enable gunicorn
```

## 5. Nginx Configuration

### 5.1 Create Nginx Site Configuration

Create `/etc/nginx/sites-available/yourproject`:

```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        root /var/www/yourproject;
    }

    location /media/ {
        root /var/www/yourproject;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/gunicorn.sock;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Host $http_host;
        proxy_redirect off;
    }
}
```

### 5.2 Enable the Site and Restart Nginx

```bash
sudo ln -s /etc/nginx/sites-available/yourproject /etc/nginx/sites-enabled/
sudo nginx -t  # Test configuration
sudo systemctl restart nginx
```

## 6. SSL with Let's Encrypt (Optional but Recommended)

### 6.1 Install Certbot

```bash
sudo apt install -y certbot python3-certbot-nginx
```

### 6.2 Obtain SSL Certificate

```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

### 6.3 Set Up Auto-Renewal

```bash
sudo systemctl status certbot.timer
sudo certbot renew --dry-run
```

## 7. Monitoring and Maintenance

### 7.1 Set Up Log Rotation

Create `/etc/logrotate.d/yourproject`:

```
/var/log/yourproject/*.log {
    weekly
    missingok
    rotate 12
    compress
    delaycompress
    notifempty
    copytruncate
}
```

### 7.2 Set Up Backups

Create a backup script at `/usr/local/bin/backup_project.sh`:

```bash
#!/bin/bash
DATE=$(date +%Y%m%d%H%M%S)
BACKUP_DIR="/backups/yourproject"
mkdir -p $BACKUP_DIR

# Backup database
pg_dump -U yourdbuser yourdbname > $BACKUP_DIR/db_$DATE.sql

# Backup media files
tar -czf $BACKUP_DIR/media_$DATE.tar.gz /var/www/yourproject/media

# Keep last 7 backups
find $BACKUP_DIR -type f -name "*.sql" -mtime +7 -delete
find $BACKUP_DIR -type f -name "*.tar.gz" -mtime +7 -delete
```

Make it executable:

```bash
chmod +x /usr/local/bin/backup_project.sh
```

### 7.3 Set Up Cron Job for Backups

```bash
crontab -e
```

Add the following line to run the backup daily at 2 AM:

```
0 2 * * * /usr/local/bin/backup_project.sh
```

## 8. Updating the Application

When you need to update your application:

```bash
cd /var/www/yourproject
source venv/bin/activate
git pull origin main
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart gunicorn
```

## 9. Monitoring

### 9.1 Set Up Error Monitoring

Consider using:
- Sentry (https://sentry.io/)
- New Relic (https://newrelic.com/)
- Datadog (https://www.datadoghq.com/)

### 9.2 Set Up Uptime Monitoring

Consider using:
- UptimeRobot (https://uptimerobot.com/)
- Pingdom (https://www.pingdom.com/)
- StatusCake (https://www.statuscake.com/)

## 10. Security Considerations

1. Keep your system and dependencies updated
2. Use strong passwords and API keys
3. Regularly review logs for suspicious activity
4. Set up a firewall (UFW)
5. Disable SSH password authentication
6. Use fail2ban to prevent brute force attacks
7. Regularly backup your data
8. Monitor disk space and server resources
9. Set up alerts for critical events
10. Regularly audit user permissions and access controls
