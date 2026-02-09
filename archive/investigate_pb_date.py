from bs4 import BeautifulSoup
import re

def investigate():
    try:
        with open(r"C:\Users\caram\krakproj\pointsbet_home.html", "r", encoding="utf-8") as f:
            html = f.read()
    except FileNotFoundError:
        print("pointsbet_home.html not found.")
        return

    soup = BeautifulSoup(html, "html.parser")
    
    # 1. Look for explicit date attributes
    print("--- Searching for elements with 'date' in attributes ---")
    for tag in soup.find_all(attrs={"data-date": True}):
        print(f"Found data-date: {tag['data-date']} in {tag.name}")
        
    for tag in soup.find_all(class_=re.compile("date", re.I)):
        print(f"Found class*='date': {tag.get('class')} Text: {tag.get_text(strip=True)[:50]}")

    # 2. Look for event containers
    print("\n--- Inspecting first 5 Event Containers ---")
    seen_containers = set()
    buttons = soup.find_all("button", attrs={"data-category": "oddsButton"})
    
    for btn in buttons:
        # Traverse up to find a container that likely holds the whole event
        # Based on previous run, Parent 7 had a lot of info.
        curr = btn
        container = None
        for i in range(8):
            curr = curr.parent
            if not curr: break
            # Heuristic: check if it contains both teams? 
            # Or just pick a high-level div
            if i == 7: container = curr
        
        if container and container not in seen_containers:
            seen_containers.add(container)
            text = container.get_text(" | ", strip=True)
            print(f"\n[Container] {text[:200]}...")
            
            # Check for date in previous siblings?
            # Sometimes date is a header BEFORE the container
            prev = container.find_previous_sibling()
            if prev:
                 print(f"  [Previous Sibling] {prev.name} Text: {prev.get_text(strip=True)[:50]}")
                 
            if len(seen_containers) >= 5: break

if __name__ == "__main__":
    investigate()
