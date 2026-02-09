from bs4 import BeautifulSoup
import csv

def parse_local_html():
    with open("pointsbet_home.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    soup = BeautifulSoup(html, "html.parser")
    buttons = soup.find_all("button", attrs={"data-test": "sportsOutcomeOddsButton"})
    
    print(f"Found {len(buttons)} odds buttons.")
    
    count = 0
    for btn in buttons:
        count += 1
        if count > 20: break
        print(f"--- Button {count} ---")
        print(f"Label: {btn.get('data-label')}")
        print(f"Property: {btn.get('data-property')}")
        print(f"Value: {btn.get('data-value')}")
        print(f"Text: {btn.get_text(strip=True)}")

if __name__ == "__main__":
    parse_local_html()
