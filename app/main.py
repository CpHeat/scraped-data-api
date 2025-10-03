import logging
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI, logger
from starlette.middleware.cors import CORSMiddleware

from app.config import settings
from app.data.connection import create_database_engine

from app.presentation.routes.genre import router as genre_router
from app.presentation.routes.book import router as book_router

@asynccontextmanager
async def lifespan(app: FastAPI) -> None:
    print("=== LIFESPAN START ===")

    # Startup
    if settings.database_url:
        create_database_engine()
        print("Database engine created")
    else:
        print("No database configuration found. Database features will be unavailable.")

    print("=== LIFESPAN YIELD ===")
    yield

    # Shutdown
    print("=== LIFESPAN SHUTDOWN ===")

if settings.debug:
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler()
        ]
    )
    logging.getLogger('app').setLevel(logging.INFO)
    logging.getLogger('uvicorn').setLevel(logging.INFO)

    # Configure SQLAlchemy logging level
    if settings.sql_debug:
        logging.getLogger('sqlalchemy.engine').setLevel(logging.INFO)
    else:
        logging.getLogger('sqlalchemy.engine').setLevel(logging.WARNING)

# Create FastAPI app instance
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    debug=settings.debug,
    description="Data Scraper API",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(genre_router)
app.include_router(book_router)

@app.get("/")
async def root() -> dict:
    return {
        "message": "Data Scraper API is running!",
        "version": settings.api_version,
        "docs": "/docs",
        "genre_endpoints": {
            "get": "/genre/all"
        },
        "book_endpoints": {
            "get": ["/book/all", "/book/get_by_title", "/book/get_by_genre", "/book/get_by_availability", "/book/get_by_price", "/book/get_by_rating", "/book/get_evolution"],
            "post": ["/book/recommend"]
        }
    }

@app.get("/health")
async def health_check() -> dict:
    return {"status": "healthy"}

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )