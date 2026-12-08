import os
import httpx

API_URL = "https://api.audius.co/v1"


async def search_tracks(query: str, limit: int = 10):
    api_key = os.getenv("AUDIUS_API_KEY")

    headers = {}
    if api_key:
        headers["x-api-key"] = api_key

    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.get(
            f"{API_URL}/tracks/search",
            params={
                "query": query,
                "limit": limit,
                "sort_method": "relevant",
            },
            headers=headers,
        )
        response.raise_for_status()
        return response.json().get("data", [])


def get_stream_url(track_id: str) -> str:
    return f"{API_URL}/tracks/{track_id}/stream"
