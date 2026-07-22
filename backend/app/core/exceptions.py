from fastapi import Request
from fastapi.responses import JSONResponse
import logging

logger = logging.getLogger("globeguide")

class GlobalGuideException(Exception):
    def __init__(self, message: str, status_code: int = 400):
        self.message = message
        self.status_code = status_code

async def global_guide_exception_handler(request: Request, exc: GlobalGuideException):
    logger.error(f"GlobalGuideException: {exc.message} on {request.url}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"success": False, "message": exc.message, "errors": {}}
    )

async def generic_exception_handler(request: Request, exc: Exception):
    logger.error(f"Unhandled Exception: {exc} on {request.url}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={"success": False, "message": "An unexpected error occurred.", "errors": {"detail": str(exc)}}
    )
