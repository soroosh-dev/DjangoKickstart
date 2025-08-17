# Django Boilerplate

A production-ready Django project template that helps you kickstart your development with best practices and common utilities pre-configured.

## 🚀 Features

- **Structured Configuration**: Environment-based settings management
- **Core Utilities**: Pre-configured middleware, throttling, and API helpers
- **Development Tools**: Query logging and debugging utilities
- **API-First**: REST framework integration with common patterns
- **Security**: Secure defaults and configurations
- **Documentation**: Comprehensive guides and checklists

## 🛠️ Quick Start

1. **Clone the repository**
   ```bash
   git clone git@github.com:soroosh-dev/DjangoKickstart.git
   cd DjangoKickstart
   ```

2. **Set up environment**
   ```bash
   cp .env_example .env
   # Edit .env with your configuration
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Rename the project** (optional)
   ```bash
   python rename_project.py
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Start the development server**
   ```bash
   python manage.py runserver
   ```

## 📚 Documentation

- [Project Structure](project_docs/PROJECT_STRUCTURE.md)
- [Configuration Guide](project_docs/CONFIGURATION.md)
- [API Development](project_docs/API_GUIDE.md)
- [Deployment](project_docs/DEPLOYMENT.md)

## 🧩 Core Components

### Middleware
- Query logging for debugging
- Request/response processing
- Performance monitoring

### Throttling
- Configurable rate limiting
- IP-based and user-based throttling
- Customizable throttling policies

### API Helpers
- Common response formats
- Error handling
- Pagination utilities

## 🔧 Development

### Environment Variables
See `.env_example` for required environment variables.

### Testing
```bash
python manage.py test
```

### Linting
```bash
flake8 .
```

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- Django Team
- Django REST Framework
- All contributors (Right now that's just me.)
