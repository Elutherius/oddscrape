from bs4 import BeautifulSoup

def inspect_event_structure():
    with open("pointsbet_home.html", "r", encoding="utf-8") as f:
        html = f.read()
    
    soup = BeautifulSoup(html, "html.parser")
    
    # Find the container for Knicks
    knicks = soup.find(string="New York Knicks")
    if knicks:
        # Traverse up to find the main event container
        container = knicks.find_parent(attrs={"data-test": "eventBannerScoreboardGrid"})
        if not container:
            container = knicks.find_parent("div", class_=lambda x: x and "event" in x)
        
        if container:
            print("Found container. Pretty printing:")
            print(container.prettify())
        else:
            print("Knicks found but container not identified.")
            # Print parent hierarchy
            curr = knicks
            for i in range(5):
                curr = curr.parent
                print(f"Parent {i}: {curr.name} {curr.attrs}")
                
    else:
        print("Knicks not found in HTML.")

if __name__ == "__main__":
    inspect_event_structure()
