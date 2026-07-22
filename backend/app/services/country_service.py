from app.services.ai_agent import ai_agent
from app.schemas.travel import CountryInfo

async def get_country_info(destination: str) -> CountryInfo:
    prompt = f"""
    You are an expert travel country agent. Provide an overview for {destination}.
    Return a JSON object with the following keys:
    - "name": Country name
    - "capital": Capital city
    - "languages": List of primary languages spoken
    - "currency": Local currency (e.g. JPY, USD)
    - "overview": A 2-3 sentence overview of why it's famous.
    - "visa_rules": A brief summary of visa rules.
    - "culture_etiquette": A short note on local customs.
    - "emergency_numbers": Emergency numbers like 911, 112, etc.
    """
    try:
        if not ai_agent.model._client.api_key:
            raise ValueError("No API key")
            
        data = await ai_agent.generate_json(prompt)
        return CountryInfo(**data)
    except Exception:
        return CountryInfo(
            name=destination.split(", ")[-1] if ", " in destination else destination,
            capital="Capital City",
            languages=["English (fallback)"],
            currency="Local Currency",
            overview=f"{destination} is a beautiful destination known for its rich history and stunning landscapes.",
            visa_rules="Check local embassy for passport validity and visa requirements.",
            culture_etiquette="Respect local customs and dress modestly in religious sites.",
            emergency_numbers="112 / 911"
        )
