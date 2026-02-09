from fetch_pointsbet import scrape_pointsbet
from process_pointsbet_data import parse_pointsbet_json
import json
import os

def run_pointsbet_pipeline():
    print("--- Starting PointsBet Scraper ---")
    data = scrape_pointsbet()
    
    os.makedirs("pointsbet_data", exist_ok=True)
    json_path = "pointsbet_data/pointsbet_scraped.json"
    
    with open(json_path, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Raw data saved to {json_path}")
    
    print("--- Processing Data to CSV ---")
    parse_pointsbet_json(json_path, "pointsbet_data")
    print("--- PointsBet Pipeline Complete ---")

if __name__ == "__main__":
    run_pointsbet_pipeline()
