import httpx
from app.core.config import settings
from app.core.logger import logger

async def fetch_unsplash_images(query: str, count: int = 3) -> list[bytes]:
    """
    Fetches images from Unsplash for a given query and returns a list of raw image bytes.
    """
    image_bytes_list = []
    try:
        url = "https://api.unsplash.com/search/photos"
        params = {
            "query": query,
            "per_page": count,
            "orientation": "landscape",
            "client_id": settings.UNSPLASH_ACCESS_KEY
        }
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.get(url, params=params)
            resp.raise_for_status()
            data = resp.json()
            results = data.get("results", [])
            
            for photo in results:
                img_url = photo["urls"]["regular"]
                img_resp = await client.get(img_url, timeout=15.0)
                img_resp.raise_for_status()
                image_bytes_list.append(img_resp.content)

    except Exception as e:
        logger.error(f"Unsplash fetch failed for '{query}': {e}")

    return image_bytes_list
