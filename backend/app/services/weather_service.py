from app.services.ai_agent import ai_agent
from app.schemas.travel import WeatherInfo

async def get_weather_info(destination: str) -> WeatherInfo:
    prompt = f"""
    You are an expert travel weather agent. Provide weather and packing information for {destination}.
    Return a JSON object with the following keys:
    - "season": A brief string describing the current or general best season.
    - "temperature_range": A string like "10°C - 25°C".
    - "forecast": A short string describing the general forecast.
    - "packing_checklist": A list of 5-8 essential items to pack.
    """
    
    # In a real app with API keys we would try/catch, fallback on mock
    try:
        if not ai_agent.model._client.api_key:
            # Fallback if no API key is provided
            raise ValueError("No API key")
            
        data = await ai_agent.generate_json(prompt)
        return WeatherInfo(**data)
    except Exception:
        # Fallback for when API keys aren't configured yet
        return WeatherInfo(
            season="Spring/Autumn (Best time)",
            temperature_range="15°C - 25°C",
            forecast="Generally sunny with occasional showers.",
            packing_checklist=["Comfortable walking shoes", "Light jacket", "Umbrella", "Power bank", "Universal adapter"]
        )
