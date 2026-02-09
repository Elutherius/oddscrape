from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(viewport={'width': 1920, 'height': 1080})
        page = context.new_page()
        
        url = "https://sportsbook.caesars.com/us/dc/bet/basketball/events/all"
        print(f"Navigating to {url}...")
        page.goto(url)
        time.sleep(10) # Let it load redirect
        
        print(f"Current URL: {page.url}")
        print(f"Page Title: {page.title()}")
        
        page.screenshot(path="debug_selection_screen.png")
        
        # Dump text to see if "District of Columbia" is text or image or what
        with open("debug_selection_text.txt", "w", encoding="utf-8") as f:
            f.write(page.inner_text("body"))
            
        browser.close()

if __name__ == "__main__":
    run()
