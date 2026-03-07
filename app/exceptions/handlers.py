from fastapi import Request, HTTPException
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette import status
import structlog
from app.exceptions.art_exceptions import ArtNotFoundException


logger = structlog.get_logger()


from fastapi.encoders import jsonable_encoder

def add_exception_handlers(app):

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        logger.warning(
            "http_exception",
            path=request.url.path,
            detail=exc.detail,
            status_code=exc.status_code,
        )

        return JSONResponse(
            status_code=exc.status_code,
            content={
                "success": False,
                "error": exc.detail,
            },
        )

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(request: Request, exc: RequestValidationError):
        errors = exc.errors()
        
        # Sanitize errors to prevent UnicodeDecodeError when binary data is present in input
        sanitized_errors = []
        for error in errors:
            new_error = dict(error)
            if "input" in new_error and isinstance(new_error["input"], bytes):
                try:
                    new_error["input"].decode("utf-8")
                except UnicodeDecodeError:
                    new_error["input"] = f"<binary data: {len(new_error['input'])} bytes>"
            sanitized_errors.append(new_error)

        logger.warning(
            "validation_error",
            path=request.url.path,
            errors=sanitized_errors,
        )

        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=jsonable_encoder({
                "success": False,
                "error": "Validation Error",
                "details": sanitized_errors,
            }),
        )

    @app.exception_handler(Exception)
    async def global_handler(request: Request, exc: Exception):
        logger.error(
            "unhandled_exception",
            path=request.url.path,
            error=str(exc),
            exc_info=True,
        )

        return JSONResponse(
            status_code=500,
            content={
                "success": False,
                "error": "Internal Server Error",
            },
        )
        
    @app.exception_handler(ArtNotFoundException)
    async def art_not_found_handler(request: Request, exc: ArtNotFoundException):
        logger.warning(
            "art_not_found",
            path=request.url.path,
            detail=exc.message,
        )
        
        return JSONResponse(
             status_code=status.HTTP_404_NOT_FOUND,
            content={
                "success": False,
                "error": exc.message,
             },
        )
        
        
        

