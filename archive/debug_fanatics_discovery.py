from playwright.sync_api import sync_playwright
import time

def discover_fanatics():
    urls = [
        "https://betfanatics.com/sportsbook"
    ]
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            viewport={'width': 1280, 'height': 720}
        )
        
        for url in urls:
            print(f"Checking {url}...")
            page = context.new_page()
            try:
                page.goto(url, timeout=30000, wait_until="domcontentloaded")
                time.sleep(5) # Wait for redirects/rendering
                
                title = page.title()
                print(f"Title: {title}")
                print(f"Final URL: {page.url}")
                
                # Screenshot
                filename = url.replace("https://", "").replace("/", "_").replace(".", "_")
                page.screenshot(path=f"debug_fanatics_{filename}.png")
                
                # Get all links
                links = page.query_selector_all("a")
                hrefs = []
                for link in links:
                    href = link.get_attribute("href")
                    if href:
                        hrefs.append(href)
                
                with open(f"fanatics_links_{filename}.txt", "w") as f:
                    for h in hrefs:
                        f.write(h + "\n")
                        
            except Exception as e:
                print(f"Error accessing {url}: {e}")
            finally:
                page.close()
        
        browser.close()

if __name__ == "__main__":
    discover_fanatics()
