from playwright.sync_api import sync_playwright
import time

def debug_nba_page():
    url = "https://on.pointsbet.ca/sports/basketball/NBA"
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={'width': 1280, 'height': 720}
        )
        
        page = context.new_page()
        try:
            print(f"Navigating to {url}")
            page.goto(url, timeout=30000, wait_until="domcontentloaded")
            time.sleep(10) # Give it plenty of time
            
            page.screenshot(path="debug_nba_page.png")
            
            buttons = page.query_selector_all('button[data-test="sportsOutcomeOddsButton"]')
            print(f"Found {len(buttons)} buttons on NBA page.")
            
            with open("debug_nba_page.html", "w", encoding="utf-8") as f:
                f.write(page.content())
                
        finally:
            page.close()
            browser.close()

if __name__ == "__main__":
    debug_nba_page()
