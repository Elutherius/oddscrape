from pm_universe.kalshi import KalshiClient
import json

def debug_kalshi():
    print("Fetching KXNBAGAME markets...")
    with KalshiClient() as client:
        # Direct client usage
        resp = client.client.get("/markets", params={"series_ticker": "KXNBAGAME", "limit": 10})
        if resp.status_code == 200:
            data = resp.json()
            markets = data.get("markets", [])
            print(f"Retrieved {len(markets)} markets for KXNBAGAME.")
            if markets:
                print(json.dumps(markets[0], indent=2))
                for m in markets:
                     print(f"Ticker: {m.get('ticker')} | Title: {m.get('title')} | Subtitle: {m.get('subtitle')}")
        else:
            print(f"Failed to fetch: {resp.status_code} {resp.text}")

        # Also try "KXNFLGAME" just in case
        print("\nFetching KXNFLGAME...")
        resp = client.client.get("/markets", params={"series_ticker": "KXNFLGAME", "limit": 10})
        if resp.status_code == 200:
             markets = resp.json().get("markets", [])
             print(f"Retrieved {len(markets)} markets for KXNFLGAME")
             for m in markets[:5]:
                 print(f"Ticker: {m.get('ticker')} | Title: {m.get('title')}")

if __name__ == "__main__":
    debug_kalshi()
