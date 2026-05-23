import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.api.contacts import router as contacts_router
from src.conf.config import setup_logging, settings
from src.database.db import engine, init_db
from src.database.models import Base

# Initialize logging
setup_logging(settings.LOG_LEVEL)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.APP_TITLE,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize database and log startup."""
    logger.info("Starting up application...")
    logger.info(f"Environment: {settings.APP_ENV}")
    logger.info(f"Database URL: {settings.database_url}")
    
    # Create all database tables
    Base.metadata.create_all(bind=engine)
    logger.info("Database tables initialized")


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Log shutdown."""
    logger.info("Shutting down application...")


# Health check endpoint
@app.get(
    "/health",
    tags=["system"],
    summary="Health check endpoint",
)
async def health_check():
    """Simple health check endpoint."""
    return {
        "status": "ok",
        "service": settings.APP_TITLE,
        "version": settings.APP_VERSION,
    }


# Include routers
app.include_router(contacts_router)

logger.info(f"FastAPI application initialized: {settings.APP_TITLE} v{settings.APP_VERSION}")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower(),
    )
