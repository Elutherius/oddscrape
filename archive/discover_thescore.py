from playwright.sync_api import sync_playwright
import time
import os

def discover_thescore():
    base_url = "https://sportsbook.thescore.bet"
    # Potential paths to check
    paths = [
        #"/",
        #"/sports/basketball/nba",
        "/sports/hockey/nhl"
    ]
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        for path_suffix in paths:
            url = base_url + path_suffix
            print(f"Checking {url}...")
            try:
                page.goto(url, timeout=30000, wait_until="domcontentloaded")
                time.sleep(5) # Wait for SPA to render
                
                title = page.title()
                print(f"Title: {title}")
                
                # Save screenshot
                safe_path = path_suffix.replace("/", "_")
                page.screenshot(path=f"thescore_debug_{safe_path}.png")
                
                # Save HTML
                with open(f"thescore_debug_{safe_path}.html", "w", encoding="utf-8") as f:
                    f.write(page.content())
                    
            except Exception as e:
                print(f"Error checking {url}: {e}")
                
        browser.close()

if __name__ == "__main__":
    discover_thescore()
