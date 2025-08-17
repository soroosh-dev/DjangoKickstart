import os
import logging
from pathlib import Path
from decouple import config
from django.db import connection
from django.utils import timezone
from django.conf import settings

# Configure logging
LOG_DIR = getattr(settings, 'LOG_DIR', 'logs')
os.makedirs(LOG_DIR, exist_ok=True)

# Get logging configuration from environment variables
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
        if not settings.DEBUG or not (LOG_TO_CONSOLE or LOG_TO_FILE):
            return self.get_response(request)

        start_time = timezone.now()
        
        # Process the request
        response = self.get_response(request)
        
        # Prepare request info
        request_info = (
            f"\n{'='*80}\n"
            f"Request: {request.method} {request.path}\n"
            f"IP: {request.META.get('REMOTE_ADDR')}\n"
            f"Time: {start_time}\n"
            f"{'='*80}\n"
        )

        # Log queries
        query_logs = []
        for query in connection.queries:
            query_log = f"\n{query['sql']}\n{'~'*80}\n"
            query_logs.append(query_log)
            
            if LOG_TO_CONSOLE:
                print(query_log)

        # Calculate total time
        total_time = timezone.now() - start_time
        time_log = f"\nTotal queries: {len(connection.queries)}\n"
        time_log += f"View processed in: {total_time}\n"
        time_log += f"{'='*80}\n"

        # Log to file if enabled
        if LOG_TO_FILE:
            log_content = request_info + ''.join(query_logs) + time_log
            logger.info(log_content)

        # Print to console if enabled
        if LOG_TO_CONSOLE:
            print(time_log)

        return response

def expose_queries_middleware(get_response):
    return QueryLogMiddleware(get_response)