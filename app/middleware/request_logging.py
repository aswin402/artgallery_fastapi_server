import time
from datetime import datetime
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
import logging
import sys

# Simple logging configuration
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    stream=sys.stdout,
)

logger = logging.getLogger(__name__)


class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # Log incoming request with left arrow
        print(f"<-  {request.method} {request.url.path}")
        
        start = time.perf_counter()
        response = await call_next(request)
        duration = int((time.perf_counter() - start) * 1000)
        
        # Log response with right arrow
        print(f"--> {request.method} {request.url.path} {response.status_code} {duration}ms")
        
        return response


def log_with_timestamp(message: str):
    """Helper function to log with timestamp format from your image"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
    print(f"[{timestamp} +0530] INFO: {message}")

