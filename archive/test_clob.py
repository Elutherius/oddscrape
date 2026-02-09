import httpx
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def test_clob_price(token_id):
    url = "https://clob.polymarket.com/prices"
    payload = [
        {"token_id": token_id, "side": "BUY"},
        {"token_id": token_id, "side": "SELL"}
    ]
    
    logger.info(f"Requests prices for token: {token_id}")
    try:
        resp = httpx.post(url, json=payload, timeout=10)
        logger.info(f"Status: {resp.status_code}")
        logger.info(f"Response: {resp.text}")
    except Exception as e:
        logger.error(f"Error: {e}")

if __name__ == "__main__":
    # Using a token ID from the user's previous example (Seahawks vs Rams)
    # Token ID for "Seahawks"
    test_clob_price("21490580128458894112510394136004992508039377707305952655652147049748590542557")
