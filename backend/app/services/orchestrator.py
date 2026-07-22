import asyncio
from app.services.ai_agent import ai_agent
from app.schemas.travel import (
    CountryInfo, WeatherInfo, VisaInfo, SafetyInfo, PackingInfo, AppsInfo,
    FoodInfo, CurrencyInfo, TransportInfo, HotelInfo, TouristPlacesInfo,
    CultureInfo, BudgetInfo, ItineraryInfo, EmergencyInfo, TravelReportData
)
from app.core.logger import logger

async def fetch_country_info(dest: str) -> CountryInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Country Research Agent. Provide geographical, demographic, and basic details about {dest}.",
        CountryInfo
    )

async def fetch_weather_info(dest: str) -> WeatherInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Weather Agent. Provide the current and general climate forecast for {dest}.",
        WeatherInfo
    )

async def fetch_visa_info(dest: str) -> VisaInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Visa Agent. Provide general tourist visa rules for visiting {dest} (assume a standard US/EU passport for baseline).",
        VisaInfo
    )

async def fetch_safety_info(dest: str) -> SafetyInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Safety Agent. Provide safety tips, crime levels, and common scams for {dest}.",
        SafetyInfo
    )

async def fetch_packing_info(dest: str) -> PackingInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Packing Agent. Suggest a comprehensive packing list for visiting {dest}.",
        PackingInfo
    )

async def fetch_apps_info(dest: str) -> AppsInfo:
    return await ai_agent.generate_structured_data(
        f"You are an Apps Agent. Recommend the best local mobile apps for a tourist in {dest} (maps, transport, food, etc.).",
        AppsInfo
    )

async def fetch_food_info(dest: str) -> FoodInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Food Agent. Recommend famous dishes, local restaurants, and street food tips in {dest}.",
        FoodInfo
    )

async def fetch_currency_info(dest: str) -> CurrencyInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Currency Agent. Provide financial tips, ATM info, and tipping customs for {dest}.",
        CurrencyInfo
    )

async def fetch_transport_info(dest: str) -> TransportInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Transportation Agent. Explain how to get around {dest} (metro, bus, taxis, airport transfers).",
        TransportInfo
    )

async def fetch_hotel_info(dest: str) -> HotelInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Hotel Agent. Suggest the best neighborhoods to stay in {dest}, along with budget, mid-range, and luxury options.",
        HotelInfo
    )

async def fetch_places_info(dest: str) -> TouristPlacesInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Tourist Places Agent. Provide a mix of must-see attractions, hidden gems, and nature spots in {dest}.",
        TouristPlacesInfo
    )

async def fetch_culture_info(dest: str) -> CultureInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Culture Agent. Explain local etiquette, greetings, dos and don'ts in {dest}.",
        CultureInfo
    )

async def fetch_budget_info(dest: str) -> BudgetInfo:
    return await ai_agent.generate_structured_data(
        f"You are a Budget Planner Agent. Estimate daily costs for visiting {dest}.",
        BudgetInfo
    )

async def fetch_itinerary_info(dest: str) -> ItineraryInfo:
    return await ai_agent.generate_structured_data(
        f"You are an Itinerary Agent. Create a balanced 3-day itinerary for {dest}.",
        ItineraryInfo
    )

async def fetch_emergency_info(dest: str) -> EmergencyInfo:
    return await ai_agent.generate_structured_data(
        f"You are an Emergency Agent. Provide crucial emergency contacts and procedures for {dest}.",
        EmergencyInfo
    )

async def generate_full_travel_report(destination: str) -> TravelReportData:
    logger.info(f"Orchestrator starting 15 agents for {destination}...")
    
    # Run all 15 LLM calls in parallel
    results = await asyncio.gather(
        fetch_country_info(destination),
        fetch_weather_info(destination),
        fetch_visa_info(destination),
        fetch_safety_info(destination),
        fetch_packing_info(destination),
        fetch_apps_info(destination),
        fetch_food_info(destination),
        fetch_currency_info(destination),
        fetch_transport_info(destination),
        fetch_hotel_info(destination),
        fetch_places_info(destination),
        fetch_culture_info(destination),
        fetch_budget_info(destination),
        fetch_itinerary_info(destination),
        fetch_emergency_info(destination)
    )
    
    report = TravelReportData(
        destination=destination,
        country=results[0],
        weather=results[1],
        visa=results[2],
        safety=results[3],
        packing=results[4],
        apps=results[5],
        food=results[6],
        currency=results[7],
        transport=results[8],
        hotel=results[9],
        places=results[10],
        culture=results[11],
        budget=results[12],
        itinerary=results[13],
        emergency=results[14]
    )
    logger.info(f"Orchestrator successfully gathered all data for {destination}.")
    return report
