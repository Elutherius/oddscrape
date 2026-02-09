from playwright.sync_api import sync_playwright
import json
import time

def intercept_network():
    base_url = "https://sportsbook.thescore.bet/sports/hockey/nhl"
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        requests_log = []

        def handle_request(request):
            if request.resource_type in ["fetch", "xhr"]:
                requests_log.append({
                    "url": request.url,
                    "method": request.method,
                    "resource_type": request.resource_type
                })
                print(f" Request: {request.method} {request.url}")

        page.on("request", handle_request)
        
        try:
            print(f"Navigating to {base_url}...")
            page.goto(base_url, timeout=60000, wait_until="domcontentloaded")
            
            # Wait a bit for subsequent requests
            time.sleep(10)
            
        except Exception as e:
            print(f"Error: {e}")
            
        finally:
            with open("thescore_network_log.json", "w") as f:
                json.dump(requests_log, f, indent=2)
            print("Network log saved to thescore_network_log.json")
            browser.close()

if __name__ == "__main__":
    intercept_network()
