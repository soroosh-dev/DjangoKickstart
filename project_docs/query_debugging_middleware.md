# Query Debugging Middleware

## Overview
The `expose_queries_middleware` is a Django middleware designed to assist in development by exposing and logging all SQL queries executed during a request/response cycle. This tool is particularly useful for debugging performance issues and understanding the database interactions of your application.

## Features
- Configurable logging destinations (console, file, or both)
- Uses `python-decouple` for environment variable management
- Logs all SQL queries executed during a request
- Includes request details (path, method, IP, timestamp)
- Shows the total processing time and query count
- Helps identify N+1 query problems
- Useful for optimizing database performance
- Namespaced environment variables (with `QLOG_` prefix)
- Default log directory set to `public/logs`

## Configuration

### Environment Variables
Set these in your `.env` file or environment:

```ini
# Enable/disable console logging (default: true)
QLOG_LOG_QUERIES_TO_CONSOLE=true

# Enable/disable file logging (default: false)
QLOG_LOG_QUERIES_TO_FILE=false

# Log level (default: DEBUG)
QLOG_LOG_LEVEL=DEBUG

# Log directory (default: 'public/logs' in project root)
LOG_DIR=public/logs
```

Note: These variables use the `QLOG_` prefix to avoid naming conflicts with other environment variables.

## Implementation

### Middleware Code
```python
# Get logging configuration from environment variables using python-decouple
LOG_TO_CONSOLE = config('QLOG_LOG_QUERIES_TO_CONSOLE', 'true').lower() == 'true'
LOG_TO_FILE = config('QLOG_LOG_QUERIES_TO_FILE', 'false').lower() == 'true'
LOG_LEVEL = config('QLOG_LOG_LEVEL', 'DEBUG')

# Configure file handler if logging to file is enabled
if LOG_TO_FILE:
    log_file = Path(LOG_DIR) / 'query_logs.log'
    file_handler = logging.FileHandler(log_file)
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    file_handler.setFormatter(file_formatter)

# Create logger
logger = logging.getLogger('query_logger')
logger.setLevel(LOG_LEVEL)
if LOG_TO_FILE:
    logger.addHandler(file_handler)

class QueryLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if not (LOG_TO_CONSOLE or LOG_TO_FILE):
            return self.get_response(request)

        start_time = timezone.now()
        response = self.get_response(request)
        
        # Log request details and queries
        self._log_request_queries(request, start_time)
        return response
```

### Enabling in Development
Add the following to your active settings file (`local.py` for example):

```python
MIDDLEWARE.append('apps.core.middlewares.expose_queries_middleware')
```

## Usage
1. Configure the logging behavior using environment variables
2. The middleware will automatically log based on your configuration
3. For each request, it will log:
   - Request method and path
   - Client IP address
   - Timestamp
   - All SQL queries executed
   - Total query count
   - Total processing time

## Example Output

### Console Output
```

SELECT "auth_user"."id", "auth_user"."password", ... FROM "auth_user" WHERE "auth_user"."id" = 1
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Total queries: 3
View processed in: 0:00:00.123456
================================================================================
```

### File Output (query_logs.log)
```
2023-08-17 14:30:45 - INFO - 
================================================================================
Request: GET /api/users/
IP: 127.0.0.1
Time: 2023-08-17 14:30:45.123456+03:30
================================================================================

SELECT "auth_user"."id", "auth_user"."username", ... FROM "auth_user"
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Total queries: 1
View processed in: 0:00:00.023456
================================================================================
```

## Best Practices
- Only enable file logging when needed to prevent disk space issues
- Be cautious of logging sensitive data in production
- Use the output to identify and optimize slow queries
- Consider using Django Debug Toolbar for a more comprehensive debugging experience
- Rotate log files in production environments

## Dependencies
- Django's database connection utilities
- Django's timezone utilities
- Python's logging module

## Notes
- The middleware adds minimal overhead to request processing
- Log files are stored in the `logs/` directory by default
- For production environments, consider using more sophisticated monitoring tools
- The middleware respects the `DEBUG` setting and will only log when `DEBUG=True`
