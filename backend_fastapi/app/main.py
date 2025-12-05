"""
Main FastAPI application entry point
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn

from app.routers import auth, chatbot, location, alerts, pilgrims, agencies, image_translator
from app.database import engine, Base
from app.utils.heat_index import start_heat_alert_scheduler
from app.utils.crowd_predict import start_crowd_alert_scheduler

# Create database tables
Base.metadata.create_all(bind=engine)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events"""
    # Startup
    start_heat_alert_scheduler()
    start_crowd_alert_scheduler()
    print("Background schedulers started")
    yield
    # Shutdown (if needed)
    print("Shutting down...")


app = FastAPI(
    title="Hajj/Umrah Assistant API",
    description="Backend API for Multilingual Hajj/Umrah Assistant App",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(agencies.router, prefix="/agency", tags=["Agency Management"])
app.include_router(pilgrims.router, prefix="/pilgrim", tags=["Pilgrim Management"])
app.include_router(location.router, prefix="/location", tags=["Location & Navigation"])
app.include_router(chatbot.router, prefix="/chatbot", tags=["Chatbot"])
app.include_router(alerts.router, prefix="/alerts", tags=["Alerts"])
app.include_router(image_translator.router, prefix="/image", tags=["Image Translation"])


@app.get("/")
async def root():
    return JSONResponse({
        "message": "Hajj/Umrah Assistant API",
        "version": "1.0.0",
        "status": "running"
    })


@app.get("/health")
async def health_check():
    return JSONResponse({"status": "healthy"})


if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)

