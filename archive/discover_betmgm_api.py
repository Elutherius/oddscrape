from playwright.sync_api import sync_playwright
import json
import os
import time

def run():
    print("Starting BetMGM Discovery...")
    # Create debug directory
    os.makedirs("debug_betmgm_responses", exist_ok=True)
    
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False, # Visible for debugging
            channel="chrome", # Use real Chrome if available to look more human
            args=["--disable-blink-features=AutomationControlled"]
        )
        context = browser.new_context(
             user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
             viewport={'width': 1280, 'height': 720}
        )
        
        # Anti-detection
        context.add_init_script("Object.defineProperty(navigator, 'webdriver', {get: () => undefined})")

        page = context.new_page()

        # Capture JSON responses
        def handle_response(response):
            print(f"DEBUG: Response received from {response.url}")
            try:
                content_type = response.headers.get("content-type", "")
                url = response.url
                print(f"Response: {url} | Type: {content_type}")
                
                if "json" in content_type:
                    print(f"Captured JSON from: {url}")
                    try:
                        data = response.json()
                        # simple timestamp + counter based name to avoid windows path issues
                        timestamp = int(time.time() * 1000)
                        safe_name = f"resp_{timestamp}_{hash(url) % 10000}"
                        file_path = f"debug_betmgm_responses/{safe_name}.json"
                        
                        with open(file_path, "w", encoding='utf-8') as f:
                            json.dump(data, f, indent=2)
                    except Exception as e:
                        print(f"Failed to save {url}: {e}")
            except Exception as e:
                print(f"Error in handle_response: {e}")
                pass

        page.on("response", handle_response)
        
        try:
            print("Navigating to NBA page...")
            # Using a generic specific sport page to trigger loading
            page.goto("https://sports.betmgm.com/en/sports/basketball-7/betting/usa-9/nba-6004", timeout=60000)
            print("Page loaded. Waiting 20 seconds for data to load...")
            time.sleep(20)
            
            # Scroll down to trigger more loads
            page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
            time.sleep(5)
            
            # Screenshot and title
            page.screenshot(path="debug_betmgm_page.png")
            print(f"Page Title: {page.title()}")

        except Exception as e:
            print(f"Error: {e}")

        except Exception as e:
            print(f"Error: {e}")
            
        print("Done. Check debug_betmgm_responses/ folder.")
        browser.close()

if __name__ == "__main__":
    run()
