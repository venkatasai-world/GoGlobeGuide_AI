from app.services.ai_agent import ai_agent
from app.schemas.travel import PlacesInfo, Place

async def get_places_info(destination: str) -> PlacesInfo:
    prompt = f"""
    You are an expert travel guide for {destination}.
    Return a JSON object with the following keys:
    - "top_attractions": A list of objects, each with "name", "description", and "type". Give 3 attractions.
    - "hidden_gems": A list of objects, each with "name", "description", and "type". Give 2 hidden gems.
    - "suggested_itinerary_days": An integer representing the ideal number of days (e.g. 3).
    - "itinerary": A list of strings, each string summarizing a day in the itinerary (e.g. "Day 1: Arrival and City Center").
    """
    try:
        if not ai_agent.model._client.api_key:
            raise ValueError("No API key")
            
        data = await ai_agent.generate_json(prompt)
        return PlacesInfo(**data)
    except Exception:
        return PlacesInfo(
            top_attractions=[
                Place(name="Central Park / Main Plaza", description="The heart of the city.", type="Landmark"),
                Place(name="National Museum", description="Rich history and artifacts.", type="Museum"),
                Place(name="Old Town", description="Historic streets and local food.", type="Culture")
            ],
            hidden_gems=[
                Place(name="Local Market", description="Authentic local experience.", type="Market"),
                Place(name="Scenic Viewpoint", description="Best sunset view in town.", type="Nature")
            ],
            suggested_itinerary_days=3,
            itinerary=[
                "Day 1: Arrival, check-in, and exploring the main plaza.",
                "Day 2: Cultural tour visiting the National Museum and Old Town.",
                "Day 3: Nature walk and departure."
            ]
        )
