from bs4 import BeautifulSoup
import json
import re

def find_json_blob():
    with open("pointsbet_home.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    soup = BeautifulSoup(html, "html.parser")
    scripts = soup.find_all("script")
    
    print(f"Found {len(scripts)} scripts.")
    
    for i, script in enumerate(scripts):
        if script.string:
            # Look for common state variable names
            if "window.__" in script.string or "INITIAL_STATE" in script.string or "json" in script.string.lower():
                print(f"--- Script {i} ---")
                print(script.string[:500] + "...") # Print start
                
                # specific check for a JSON object assignment
                match = re.search(r'window\.__INITIAL_STATE__\s*=\s*({.*});?', script.string)
                if match:
                    print("FOUND INITIAL STATE!")
                    try:
                        data = json.loads(match.group(1))
                        print("Keys in state:", data.keys())
                    except:
                        print("Could not parse JSON directly.")

if __name__ == "__main__":
    find_json_blob()
