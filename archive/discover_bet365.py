from playwright.sync_api import sync_playwright
import time

def discover():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True) # Headless=True for background
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        try:
            page.goto("https://www.bet365.com/#/HO/", timeout=60000, wait_until="networkidle")
            time.sleep(5)
            
            sports_to_check = ["American Football", "Hockey"]
            
            for sport in sports_to_check:
                try:
                    # Go back home each time to reset state if needed
                    page.goto("https://www.bet365.com/#/HO/", timeout=60000, wait_until="networkidle")
                    time.sleep(2)
                    
                    print(f"Attempting to find '{sport}'...")
                    # Using a more specific selector strategy if possible, or just text
                    # Often "Hockey" might be "Ice Hockey" or just "Hockey" on bet365
                    page.click(f"text={sport}", timeout=5000)
                    time.sleep(3)
                    print(f"Clicked '{sport}'. New URL: {page.url}")
                except Exception as e:
                    print(f"Failed to process '{sport}': {e}")
                    
        except Exception as e:
            print(f"General Error: {e}")
        finally:
            browser.close()

if __name__ == "__main__":
    discover()
