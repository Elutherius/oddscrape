from playwright.sync_api import sync_playwright
import time
import json

def discover_pointsbet():
    # PointsBet Canada
    url = "https://on.pointsbet.ca"
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={'width': 1280, 'height': 720}
        )
        
        print(f"Checking {url}...")
        page = context.new_page()
        try:
            page.goto(url, timeout=30000, wait_until="domcontentloaded")
            time.sleep(5) 
            
            title = page.title()
            print(f"Title: {title}")
            print(f"Final URL: {page.url}")
            
            # Screenshot
            page.screenshot(path="debug_pointsbet_home.png")
            
            # Get links to try and find leagues
            links = page.query_selector_all("a")
            hrefs = []
            for link in links:
                href = link.get_attribute("href")
                text = link.inner_text().strip()
                if href:
                    hrefs.append(f"{text} | {href}")
            
            with open("pointsbet_links.txt", "w", encoding='utf-8') as f:
                for h in hrefs:
                    f.write(h + "\n")

            # Try to grab some market text to see if it renders
            # Inspecting common classes (guessing for now, will refine based on next step or previous knowledge if strictly following thought process)
            # Actually, let's just dump the page content to a file to inspect locally/with tools
            with open("pointsbet_home.html", "w", encoding='utf-8') as f:
                f.write(page.content())
                
        except Exception as e:
            print(f"Error accessing {url}: {e}")
        finally:
            page.close()
        
        browser.close()

if __name__ == "__main__":
    discover_pointsbet()
