import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("consolidated_odds.csv")

# Convert types
df["Moneyline"] = pd.to_numeric(df["Moneyline"], errors='coerce')
df["Game_Date"] = pd.to_datetime(df["Game_Date"], errors='coerce')

# Get unique sportsbooks
sportsbooks = sorted([str(s) for s in df["Source"].unique() if pd.notna(s)])
print(f"Sportsbooks: {sportsbooks}")
print()

# Build rows - check first few events
rows = []
event_count = 0

for (sport, event, game_date), event_df in df.groupby(["Sport", "Event", "Game_Date"]):
    event_count += 1
    print(f"\n{'='*80}")
    print(f"EVENT {event_count}: {sport} - {event}")
    print(f"{'='*80}")
    
    for selection in event_df["Selection"].unique():
        if pd.isna(selection):
            continue
            
        selection_df = event_df[event_df["Selection"] == selection]
        print(f"\n  Selection: {selection}")
        
        # Add odds from each sportsbook
        odds_values = []
        for book in sportsbooks:
            book_odds = selection_df[selection_df["Source"] == book]["Moneyline"].values
            if len(book_odds) > 0:
                print(f"    {book}: {book_odds[0]}")
                odds_values.append(book_odds[0])
            else:
                print(f"    {book}: —")
        
        print(f"  Total books with odds: {len(odds_values)}")
        
        if len(odds_values) >= 2:
            print(f"  ✓ INCLUDED (has {len(odds_values)} books)")
        else:
            print(f"  ✗ SKIPPED (only {len(odds_values)} book)")
    
    if event_count >= 5:  # Only check first 5 events
        break
