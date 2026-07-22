from fastapi import APIRouter
from app.schemas.common import BaseResponse

router = APIRouter()

@router.get("/health", response_model=BaseResponse[dict])
async def health_check():
    return BaseResponse(success=True, message="OK", data={})
