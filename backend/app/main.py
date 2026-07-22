from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1.router import api_router
from app.core.exceptions import GlobalGuideException, global_guide_exception_handler, generic_exception_handler
from app.api.v1.endpoints import health

def get_application() -> FastAPI:
    application = FastAPI(
        title=settings.PROJECT_NAME,
        description="Backend API for GlobeGuide AI Travel Planner",
        version="1.0.0",
        openapi_url="/api/v1/openapi.json"
    )

    # Allow CORS
    application.add_middleware(
        CORSMiddleware,
        allow_origins=[
            settings.FRONTEND_URL,
            settings.FRONTEND_PRODUCTION_URL,
            "http://localhost:3000",
            "http://localhost:5173",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Exception handlers
    application.add_exception_handler(GlobalGuideException, global_guide_exception_handler)
    application.add_exception_handler(Exception, generic_exception_handler)

    # Include routers
    application.include_router(api_router, prefix="/api/v1")
    
    # Also expose /health at root for Render health checks
    application.include_router(health.router)

    return application

app = get_application()
