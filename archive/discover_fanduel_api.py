from playwright.sync_api import sync_playwright
import json
import os
import time

def run():
    print("Starting FanDuel Discovery...")
    # Create debug directory
    os.makedirs("debug_fanduel_responses", exist_ok=True)
    
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False, # Visible for debugging/verification
            channel="chrome" # Use real Chrome if available to look more human
        )
        context = browser.new_context(
             user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
             viewport={'width': 1280, 'height': 720}
        )
        
        page = context.new_page()

        # Capture JSON responses
        def handle_response(response):
            try:
                if "json" in response.headers.get("content-type", ""):
                    url = response.url
                    # Filter for likely API candidates
                    if "api" in url or "data" in url or "prices" in url:
                        print(f"Captured JSON from: {url}")
                        try:
                            data = response.json()
                            # simple timestamp + counter based name to avoid windows path issues
                            timestamp = int(time.time() * 1000)
                            safe_name = f"resp_{timestamp}_{hash(url) % 10000}"
                            file_path = f"debug_fanduel_responses/{safe_name}.json"
                            
                            with open(file_path, "w", encoding='utf-8') as f:
                                json.dump(data, f, indent=2)
                            print(f"Saved: {file_path}")
                        except Exception as e:
                            print(f"Failed to save {url}: {e}")
            except Exception as e:
                pass

        page.on("response", handle_response)
        
        try:
            print("Navigating to NBA page...")
            page.goto("https://sportsbook.fanduel.com/navigation/nba", timeout=60000)
            print("waiting 10 seconds for data to load...")
            time.sleep(10)
            
            print("Navigating to NFL page...")
            page.goto("https://sportsbook.fanduel.com/navigation/nfl", timeout=60000)
            print("waiting 10 seconds for data to load...")
            time.sleep(10)
            
        except Exception as e:
            print(f"Error: {e}")
            
        print("Done. Check debug_fanduel_responses/ folder.")
        browser.close()

if __name__ == "__main__":
    run()
