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

        print("Navigating to Caesars Sportsbook NBA...")
        # Try specific NBA URL
        # CAESARS often uses /us/[state]/bet/basketball/nba
        url = "https://sportsbook.caesars.com/us/dc/bet/basketball/events/all" 
        page.goto(url)

        # Listen for network requests
        page.on("response", lambda response: check_response(response))

        print("Waiting for page to load...")
        try:
            page.wait_for_selector(".EventCard", timeout=15000) # Guessing class name or use generic
        except:
             print("EventCard not found, waiting generic...")
             time.sleep(10)

        print(f"Page Title: {page.title()}")
        
        # Snapshot
        page.screenshot(path="debug_caesars_nba.png")
        
        # Dump HTML to check structure
        with open("debug_caesars_nba.html", "w", encoding="utf-8") as f:
            f.write(page.content())
            
        browser.close()

def check_response(response):
    if "json" in response.headers.get("content-type", ""):
        # Filter for likely API calls
        if "api" in response.url or "feed" in response.url or "get" in response.url:
            print(f"JSON Response: {response.url}")

if __name__ == "__main__":
    run()
