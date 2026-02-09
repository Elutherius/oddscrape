import pandas as pd
import os

INPUT_FILE = "consolidated_odds.csv"
OUTPUT_FILE = "cross_bets_matrix.csv"

def analyze_cross_bets():
    if not os.path.exists(INPUT_FILE):
        print(f"File {INPUT_FILE} not found.")
        return

    print(f"Reading {INPUT_FILE}...")
    df = pd.read_csv(INPUT_FILE)
    
    # Pivot Table: Index=[Sport, Event, Selection], Columns=Source
    print("Grouping and Pivoting...")
    
    # We want rows where multiple sources have odds for the same selection
    pivot = df.pivot_table(
        index=["Sport", "Event", "Selection"], 
        columns="Source", 
        values="Moneyline", 
        aggfunc='first'
    )
    
    # Count sources per row
    pivot["Source_Count"] = pivot.notna().sum(axis=1)
    
    # Filter: > 1 Source
    cross_bets = pivot[pivot["Source_Count"] > 1].copy()
    
    if cross_bets.empty:
        print("No cross-bet information found (no events shared by >1 source).")
        # Debugging: Show sample events
        print("Sample Events from CSV:")
        print(df[["Source", "Event", "Selection"]].head(10))
        return

    # Sort
    cross_bets = cross_bets.sort_index()
    
    # Calculate Spread? (Max - Min)
    # Get columns that are Sources (exclude Source_Count)
    source_cols = [c for c in cross_bets.columns if c != "Source_Count"]
    
    cross_bets["Max_Odds"] = cross_bets[source_cols].max(axis=1)
    cross_bets["Min_Odds"] = cross_bets[source_cols].min(axis=1)
    cross_bets["Spread"] = cross_bets["Max_Odds"] - cross_bets["Min_Odds"]
    
    # Filter out zero spreads (where books agree)
    cross_bets = cross_bets[cross_bets["Spread"] > 0]
    
    # Add Game_Date back
    cross_bets = cross_bets.reset_index()
    # Get first date and live status for each event
    date_map = df[['Sport', 'Event', 'Game_Date', 'Is_Live']].drop_duplicates(['Sport', 'Event'], keep='first')
    cross_bets = pd.merge(cross_bets, date_map, on=['Sport', 'Event'], how='left')
    
    # Reorder columns
    cols = ["Sport", "Game_Date", "Is_Live", "Event", "Selection"] + [c for c in cross_bets.columns if c not in ["Sport", "Game_Date", "Is_Live", "Event", "Selection"]]
    cross_bets = cross_bets[cols]
    
    # Save
    cross_bets.to_csv(OUTPUT_FILE, index=False)
    print(f"\nFound {len(cross_bets)} cross-bet opportunities.")
    print(f"Saved matrix to {OUTPUT_FILE}")
    print(cross_bets.head())

if __name__ == "__main__":
    analyze_cross_bets()
