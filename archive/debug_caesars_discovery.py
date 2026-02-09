from playwright.sync_api import sync_playwright
import time
import json

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        )
        page = context.new_page()

        print("Navigating to Caesars Sportsbook...")
        # Try a generic US URL
        page.goto("https://sportsbook.caesars.com/us/dc/bet") # DC is often open or try a generic one

        # Listen for network requests
        page.on("response", lambda response: check_response(response))

        print("Waiting for page to load...")
        try:
            page.wait_for_selector("div", timeout=10000) # Generic wait
            time.sleep(10) # Wait for extra XHR
        except Exception as e:
            print(f"Error waiting: {e}")

        print(f"Page Title: {page.title()}")
        
        # Snapshot
        page.screenshot(path="debug_caesars_home.png")
        
        browser.close()

def check_response(response):
    if "json" in response.headers.get("content-type", ""):
        # Filter for likely API calls
        if "api" in response.url or "feed" in response.url or "get" in response.url:
            print(f"JSON Response: {response.url}")
            try:
                # limited print
                # print(response.json()) 
                pass
            except:
                pass

if __name__ == "__main__":
    run()
