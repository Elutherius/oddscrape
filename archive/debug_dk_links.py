
from playwright.sync_api import sync_playwright

def find_league_urls():
    # We will visit the Soccer and Table Tennis hubs to find the real links
    urls_to_check = [
        "https://sportsbook.draftkings.com/sports/soccer",
        "https://sportsbook.draftkings.com/sports/basketball",
        "https://sportsbook.draftkings.com/sports/table-tennis"
    ]
    
    print("Searching for correct league URLs...")
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        for hub_url in urls_to_check:
            print(f"\nChecking Hub: {hub_url}")
            try:
                # Go to main page first? No, try direct.
                # Increase timeout to 60s
                page.goto(hub_url, timeout=60000, wait_until="domcontentloaded")
                
                # Don't wait for networkidle, it might never happen with ads/streaming
                # Just wait for a link container
                try: 
                    page.wait_for_selector("a[href*='/leagues/']", timeout=15000)
                except:
                    print("  No 'leagues' links found quickly. Continuing search...")

                # Extract all links that look like league pages
                links = page.query_selector_all("a")
                print(f"Found {len(links)} links. Filtering for targets...")
                
                # targets we are looking for
                targets = ["La Liga", "Serie A", "Elite", "Primeira", "Ligue 1", "Colombia", "Argentina"]
                
                found_count = 0
                for link in links:
                    text = link.inner_text().strip()
                    href = link.get_attribute("href")
                    
                    if href and any(t.lower() in text.lower() for t in targets):
                        print(f" MATCH FOUND: Text='{text}' | URL='{href}'")
                        found_count += 1
                        
                if found_count == 0:
                    print(f"  No obvious matches found in {hub_url}. Printing first 20 'league' links:")
                    printed = 0
                    for link in links:
                        href = link.get_attribute("href")
                        text = link.inner_text().strip()
                        if href and "/leagues/" in href and len(text) > 2:
                            print(f"  Possible: {text} -> {href}")
                            printed += 1
                            if printed > 20: break
                            
            except Exception as e:
                print(f"Error checking hub: {e}")
                
        browser.close()

if __name__ == "__main__":
    find_league_urls()
