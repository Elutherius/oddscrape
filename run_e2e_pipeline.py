"""
E2E Betting Data Pipeline Runner
--------------------------------
Runs the full data acquisition and consolidation process:
1. Fetch Polymarket Data (API)
2. Scrape DraftKings Data (Playwright)
3. Consolidate Odds (CSV Processing)
"""

import subprocess
import sys
import time
import os

def run_command(command, description):
    """Runs a shell command and prints status."""
    print(f"\n[{time.strftime('%H:%M:%S')}] STARTING: {description}")
    print(f"Command: {command}")
    
    start = time.time()
    try:
        # Use shell=True for windows command compatibility if needed, 
        # but list format is safer generally. 
        # For 'python -m ...', list format is fine.
        if isinstance(command, str):
            cmd_list = command.split()
        else:
            cmd_list = command
            
        # Using shell=True for Windows to handle python path resolution simply
        result = subprocess.run(command, shell=True, check=True)
        
        duration = time.time() - start
        print(f"[{time.strftime('%H:%M:%S')}] COMPLETED: {description} (took {duration:.2f}s)")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"[{time.strftime('%H:%M:%S')}] FAILED: {description}")
        print(f"Error: {e}")
        return False

def main():
    # Ensure we run from the script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(script_dir)
    print(f"Working Directory set to: {script_dir}")

    print("========================================")
    print("   BETTING ODDS E2E PIPELINE RUNNER     ")
    print("========================================")
    
    total_start = time.time()
    
    # 1. Polymarket Fetch (Active Sports Only)
    # Using --active and --category Sports to optimize speed
    if not run_command("python -m pm_universe fetch --active --category Sports", "Polymarket Data Fetch"):
        print(">> Polymarket fetch failed (non-critical).")

    # 2. DraftKings Scrape & Convert
    if not run_command("python fetch_dk_playwright.py", "DraftKings Scraper"):
        print(">> DraftKings scrape failed.")
    else:
        if not run_command("python convert_dk_json_to_csv.py", "DraftKings Conversion"):
            print(">> DraftKings conversion failed.")

    # 3. FanDuel Scrape
    if not run_command("python fetch_fanduel.py", "FanDuel Scraper"):
        print(">> FanDuel step failed (non-critical), continuing...")

    # 4. PointsBet Scrape & Process
    if not run_command("python fetch_pointsbet.py", "PointsBet Scraper"):
        print(">> PointsBet scrape failed (non-critical), continuing...")
    else:
        # Only run processor if scrape succeeded
        if not run_command("python process_pointsbet_data.py", "PointsBet Processing"):
            print(">> PointsBet processing failed.")

    # 5. Kalshi Fetch
    if not run_command("python fetch_kalshi.py", "Kalshi Fetch"):
         print(">> Kalshi fetch failed (non-critical), continuing...")

    # 6. Consolidation
    if not run_command("python consolidate_odds.py", "Data Consolidation"):
        print("Pipeline aborted due to Consolidation failure.")
        return

    total_duration = time.time() - total_start
    print("\n========================================")
    print(f"   ALL SYSTEMS GO - PIPELINE SUCCESS    ")
    print(f"   Total Duration: {total_duration:.2f}s   ")
    print("========================================")
    print("Output available in: consolidated_odds.csv")

if __name__ == "__main__":
    main()
