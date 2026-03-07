from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse

from app.core.config import settings
from app.core.logger import setup_logging
from app.exceptions.handlers import add_exception_handlers
from app.middleware.request_logging import RequestLoggingMiddleware
from app.routes.router import api_router
from fastapi.staticfiles import StaticFiles





setup_logging()

app = FastAPI()

 
# Middleware
app.add_middleware(RequestLoggingMiddleware)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Exception Handlers
add_exception_handlers(app)


# server root=======================================
@app.get("/")
async def server():
    return PlainTextResponse(content="server is running")



app.include_router(api_router)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

#health=============================================
@app.get("/health")
async def health():
    return {
        "status": "ok",
        "message": f"server is running {settings.environment}"
    }
    
#route not found====================================== 
@app.get("/*")
async def notfound():
    return {
        "status": 404,
        "message": "route not found"
    }