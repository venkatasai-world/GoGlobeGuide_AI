from pydantic import BaseModel, Field
from typing import List, Optional

class TravelPlanRequest(BaseModel):
    destination: str = Field(..., description="The travel destination (city, country)")

# 1. Country Research Agent
class CountryInfo(BaseModel):
    geography: str
    capital: str
    languages: List[str]
    population: str
    time_zone: str
    currency: str
    religion: str
    internet_availability: str

# 2. Weather Agent
class WeatherInfo(BaseModel):
    current_weather: str
    temperature: str
    rain_probability: str
    uv_index: str
    best_season: str
    sunrise_sunset: str

# 3. Visa Agent
class VisaInfo(BaseModel):
    visa_required: bool
    visa_free: bool
    documents_needed: List[str]
    processing_time: str
    fees: str
    immigration_rules: str

# 4. Safety Agent
class SafetyInfo(BaseModel):
    crime_level: str
    unsafe_neighborhoods: List[str]
    tourist_scams: List[str]
    emergency_numbers: str
    health_advisories: str
    women_traveler_tips: str

# 5. Packing Agent
class PackingInfo(BaseModel):
    clothes: List[str]
    shoes: List[str]
    medicines: List[str]
    electronics: List[str]  # Chargers, power adapters
    documents: List[str]    # Travel insurance, passport copies

# 6. Apps Agent
class AppsInfo(BaseModel):
    maps: str
    translation: str
    taxi: str
    public_transport: str
    food_delivery: str
    currency_converter: str
    messaging: str

# 7. Food Agent
class FoodInfo(BaseModel):
    famous_dishes: List[str]
    vegetarian_options: List[str]
    halal_food: List[str]
    local_restaurants: List[str]
    street_food_tips: str
    food_safety_advice: str

# 8. Currency Agent
class CurrencyInfo(BaseModel):
    exchange_rate: str
    atm_information: str
    cash_vs_card: str
    mobile_payment_apps: List[str]
    tipping_customs: str

# 9. Transportation Agent
class TransportInfo(BaseModel):
    metro: str
    bus: str
    train: str
    airport_transfer: str
    ride_sharing: List[str]
    local_transport_cards: str

# 10. Hotel Agent
class HotelInfo(BaseModel):
    safe_areas: List[str]
    luxury_options: List[str]
    mid_range_options: List[str]
    budget_options_hostels: List[str]

# 11. Tourist Places Agent
class Place(BaseModel):
    name: str
    description: str

class TouristPlacesInfo(BaseModel):
    must_see: List[Place]
    hidden_gems: List[Place]
    museums: List[Place]
    parks_nature: List[Place]
    nightlife: List[Place]

# 12. Culture Agent
class CultureInfo(BaseModel):
    greetings: str
    local_customs: str
    dress_code: str
    photography_etiquette: str
    dos_and_donts: List[str]

# 13. Budget Agent
class BudgetInfo(BaseModel):
    flights_estimate: str
    hotel_per_night: str
    food_per_day: str
    transport_per_day: str
    attractions_estimate: str
    total_daily_estimate: str

# 14. Itinerary Agent
class ItineraryDay(BaseModel):
    day: str
    morning: str
    afternoon: str
    evening: str

class ItineraryInfo(BaseModel):
    days: List[ItineraryDay]

# 15. Emergency Agent
class EmergencyInfo(BaseModel):
    embassy_details: str
    police: str
    ambulance: str
    hospitals: List[str]
    lost_passport_procedure: str

# Master Report
class TravelReportData(BaseModel):
    destination: str
    country: CountryInfo
    weather: WeatherInfo
    visa: VisaInfo
    safety: SafetyInfo
    packing: PackingInfo
    apps: AppsInfo
    food: FoodInfo
    currency: CurrencyInfo
    transport: TransportInfo
    hotel: HotelInfo
    places: TouristPlacesInfo
    culture: CultureInfo
    budget: BudgetInfo
    itinerary: ItineraryInfo
    emergency: EmergencyInfo
