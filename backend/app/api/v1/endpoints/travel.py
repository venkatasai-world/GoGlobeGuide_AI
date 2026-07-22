from fastapi import APIRouter, Query, BackgroundTasks
from fastapi.responses import Response

from app.schemas.common import BaseResponse
from app.schemas.travel import TravelPlanRequest, WeatherInfo, CountryInfo, TouristPlacesInfo
from app.services.orchestrator import (
    generate_full_travel_report, fetch_weather_info, fetch_country_info, fetch_places_info
)
from app.services.pdf_service import generate_travel_pdf
from app.core.logger import logger

router = APIRouter()

@router.post("/plan", response_model=BaseResponse[dict])
async def plan_trip(request: TravelPlanRequest, background_tasks: BackgroundTasks):
    logger.info(f"Planning trip to {request.destination}")
    return BaseResponse(
        success=True, 
        message="Trip planned successfully", 
        data={"destination": request.destination, "status": "processing"}
    )

@router.get("/weather", response_model=BaseResponse[WeatherInfo])
async def get_weather(destination: str = Query(..., description="The travel destination")):
    logger.info(f"Fetching weather for {destination}")
    data = await fetch_weather_info(destination)
    return BaseResponse(success=True, message="Weather fetched", data=data)

@router.get("/country", response_model=BaseResponse[CountryInfo])
async def get_country(destination: str = Query(..., description="The travel destination")):
    logger.info(f"Fetching country info for {destination}")
    data = await fetch_country_info(destination)
    return BaseResponse(success=True, message="Country info fetched", data=data)

@router.get("/places", response_model=BaseResponse[TouristPlacesInfo])
async def get_places(destination: str = Query(..., description="The travel destination")):
    logger.info(f"Fetching places for {destination}")
    data = await fetch_places_info(destination)
    return BaseResponse(success=True, message="Places fetched", data=data)


@router.get("/report", response_class=Response)
async def get_report(destination: str = Query(..., description="The travel destination")):
    logger.info(f"Generating full 15-Agent PDF report for {destination}")
    # 1. Orchestrator runs all 15 agents
    full_report_data = await generate_full_travel_report(destination)
    
    # 2. PDF Generator creates the actual PDF bytes
    pdf_bytes = await generate_travel_pdf(full_report_data)
    
    return Response(
        content=pdf_bytes,
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="TravelGenie_{destination}.pdf"'}
    )
