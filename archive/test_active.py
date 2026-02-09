import httpx
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_active_filter():
    url = "https://gamma-api.polymarket.com/markets"
    
    # Test strict "active=true" and "closed=false"
    params = {
        "limit": 50,
        "active": "true",
        "closed": "false",
        "order": "id",
        "ascending": "false" # Get recent ones to be sure
    }
    
    logger.info("Testing params: active=true, closed=false...")
    try:
        resp = httpx.get(url, params=params, timeout=10)
        resp.raise_for_status()
        data = resp.json()
        
        count = len(data)
        logger.info(f"Got {count} items.")
        
        if count > 0:
            # Check a few items
            closed_count = sum(1 for m in data if m.get("closed") is True)
            active_count = sum(1 for m in data if m.get("active") is True)
            
            logger.info(f"Items with closed=True: {closed_count}")
            logger.info(f"Items with active=True: {active_count}")
            
            if closed_count == 0:
                logger.info("SUCCESS: Server-side filtering seems to work for 'closed=false'")
            else:
                logger.info("FAILURE: Server returned closed markets.")
                
    except Exception as e:
        logger.error(f"Error: {e}")

if __name__ == "__main__":
    test_active_filter()
