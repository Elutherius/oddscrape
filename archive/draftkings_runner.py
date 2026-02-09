
# draftkings_runner.py
# This script runs the full DraftKings extraction pipeline:
# 1. Scrape data via Playwright
# 2. Convert and save data to CSVs

import fetch_dk_playwright
import convert_dk_json_to_csv
import time

def run_pipeline():
    print("====================")
    print("DraftKings Data Pipeline")
    print("====================\n")
    
    start_time = time.time()
    
    # Step 1: Scrape
    print("--- STEP 1: SCRAPING (Headless) ---")
    try:
        fetch_dk_playwright.scrape_dk_multisport()
        print(">> Scrape Complete!")
    except Exception as e:
        print(f"CRITICAL ERROR in Scraping Phase: {e}")
        return

    print("\n")
    
    # Step 2: Convert
    print("--- STEP 2: PARSING & SAVING CSV ---")
    try:
        convert_dk_json_to_csv.parse_dk_json()
        print(">> Parsing Complete!")
    except Exception as e:
        print(f"CRITICAL ERROR in Parsing Phase: {e}")
        return

    elapsed = time.time() - start_time
    print("\n====================")
    print(f"PIPELINE SUCCESS | Duration: {elapsed:.2f}s")
    print("Output Folder: c:\\Users\\caram\\krakproj\\draftkings_data\\")
    print("====================")

if __name__ == "__main__":
    run_pipeline()
