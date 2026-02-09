from playwright.sync_api import sync_playwright
import time

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False) # Headless=False to see what happens if user watches
        page = browser.new_page()
        
        url = "https://sportsbook.caesars.com/us/dc/bet/basketball/events/all"
        print(f"Navigating to {url}...")
        page.goto(url)
        
        print("Waiting for content (15s)...")
        time.sleep(15)
        
        # Check for specific text to identify containers
        keywords = ["Spread", "Money Line", "Total", "Celtics", "Lakers", "Warriors", "Knicks"]
        
        found = False
        for kw in keywords:
            elements = page.get_by_text(kw).all()
            if elements:
                print(f"Found keyword '{kw}' in {len(elements)} elements.")
                found = True
                for i, el in enumerate(elements[:3]): # Check first 3
                    try:
                        class_name = el.get_attribute("class")
                        parent_class = el.locator("..").get_attribute("class")
                        grandparent_class = el.locator("../..").get_attribute("class")
                        print(f"  [{i}] Class: {class_name}")
                        print(f"      Parent Class: {parent_class}")
                        print(f"      Grandparent Class: {grandparent_class}")
                        print(f"      Text: {el.inner_text()}")
                    except Exception as e:
                        print(f"      Error: {e}")
        
        if not found:
            print("No keywords found. Dumping body classes...")
            # Dump all classes of divs with text
            divs = page.locator("div").all()
            count = 0
            for div in divs:
                if count > 20: break
                txt = div.inner_text()
                if len(txt) > 5 and len(txt) < 50:
                    print(f"Div text: {txt} | Class: {div.get_attribute('class')}")
                    count += 1

        browser.close()

if __name__ == "__main__":
    run()
