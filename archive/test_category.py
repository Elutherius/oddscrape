import httpx
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_category_filter(category):
    url = "https://gamma-api.polymarket.com/markets"
    # Try different common parameter names
    for param in ["category", "tag", "tags"]:
        params = {
            "limit": 10,
            param: category
        }
        logger.info(f"Testing param '{param}={category}'...")
        try:
            resp = httpx.get(url, params=params, timeout=10)
            resp.raise_for_status()
            data = resp.json()
            
            if not isinstance(data, list):
                logger.info("Response is not a list.")
                continue
                
            count = len(data)
            logger.info(f"Got {count} items.")
            
            if count > 0:
                # Check if the returned items actually match the category
                first_cat = data[0].get("category")
                logger.info(f"First item category: {first_cat}")
                
        except Exception as e:
            logger.error(f"Error: {e}")

if __name__ == "__main__":
    test_category_filter("Sports")
