import httpx
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_limit(limit):
    url = "https://gamma-api.polymarket.com/markets"
    params = {
        "limit": limit,
        "order": "id",
        "ascending": "true",
        "offset": 0
    }
    logger.info(f"Testing limit={limit}...")
    try:
        resp = httpx.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        count = len(data) if isinstance(data, list) else 0
        logger.info(f"Requested {limit}, got {count} items.")
        return count
    except Exception as e:
        logger.error(f"Error: {e}")
        return 0

if __name__ == "__main__":
    test_limit(500)
    test_limit(1000)
