from fastapi import APIRouter
from app.api.v1.endpoints import travel
from app.api.v1.endpoints import health

api_router = APIRouter()

# The requirements state endpoints should be /api/v1/travel/* and /health (or /api/v1/health)
# Let's map /travel under api_router
api_router.include_router(travel.router, prefix="/travel", tags=["travel"])

# Let's also expose health on the v1 router for consistency, but we'll also map it to root later
api_router.include_router(health.router, tags=["health"])
