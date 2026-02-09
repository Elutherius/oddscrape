import pandas as pd
import numpy as np

def calculate_implied_prob(odds):
    """Calculate implied probability from American odds."""
    if pd.isna(odds):
        return np.nan
    if odds > 0:
        return 100 / (odds + 100)
    else:
        return -odds / (-odds + 100)

# Load data
df = pd.read_csv("consolidated_odds.csv")

# Convert types
df["Moneyline"] = pd.to_numeric(df["Moneyline"], errors='coerce')
df["Game_Date"] = pd.to_datetime(df["Game_Date"], errors='coerce')

print("="*80)
print("DATA OVERVIEW")
print("="*80)
print(f"Total rows: {len(df)}")
print(f"Unique events: {df['Event'].nunique()}")
print(f"Unique sources: {df['Source'].nunique()}")
print()

# Get unique sportsbooks
sportsbooks = sorted([str(s) for s in df["Source"].unique() if pd.notna(s)])
print(f"Sportsbooks: {sportsbooks}")
print()

# Build the display dataframe row by row
rows = []

for (sport, event, game_date), event_df in df.groupby(["Sport", "Event", "Game_Date"]):
    for selection in event_df["Selection"].unique():
        if pd.isna(selection):
            continue
            
        selection_df = event_df[event_df["Selection"] == selection]
        
        row = {
            "Sport": sport,
            "Event": event,
            "Game_Date": game_date,
            "Selection": selection,
            "Is_Live": selection_df["Is_Live"].iloc[0] if len(selection_df) > 0 else False
        }
        
        # Add odds from each sportsbook
        odds_values = []
        for book in sportsbooks:
            book_odds = selection_df[selection_df["Source"] == book]["Moneyline"].values
            if len(book_odds) > 0:
                row[book] = book_odds[0]
                odds_values.append(book_odds[0])
            else:
                row[book] = np.nan
        
        # Calculate statistics
        if len(odds_values) > 0:
            row["Best_Odds"] = max(odds_values)
            row["Worst_Odds"] = min(odds_values) if len(odds_values) > 1 else max(odds_values)
            row["Spread"] = max(odds_values) - min(odds_values) if len(odds_values) > 1 else 0
            row["Books"] = len(odds_values)
            
            # Calculate total implied probability for this selection across all books
            implied_probs = [calculate_implied_prob(odds) for odds in odds_values]
            row["Avg_Implied_Prob"] = np.mean(implied_probs) * 100  # As percentage
            
            rows.append(row)

# Create dataframe
display_df = pd.DataFrame(rows)

print("="*80)
print("BUILT DATAFRAME")
print("="*80)
print(f"Total rows: {len(display_df)}")
print(f"Columns: {list(display_df.columns)}")
print()

if len(display_df) > 0:
    # Sort by Spread descending
    display_df = display_df.sort_values(by="Spread", ascending=False)
    
    # Reorder columns
    base_cols = ["Sport", "Event", "Game_Date", "Selection", "Is_Live"]
    stat_cols = ["Best_Odds", "Worst_Odds", "Spread", "Books", "Avg_Implied_Prob"]
    
    # Check which columns exist
    print("="*80)
    print("COLUMN CHECK")
    print("="*80)
    print("Base columns exist:")
    for col in base_cols:
        exists = col in display_df.columns
        print(f"  {col}: {exists}")
    
    print("\nSportsbook columns exist:")
    for book in sportsbooks:
        exists = book in display_df.columns
        print(f"  {book}: {exists}")
    
    print("\nStat columns exist:")
    for col in stat_cols:
        exists = col in display_df.columns
        print(f"  {col}: {exists}")
    print()
    
    # Reorder: base info, sportsbook odds, stats
    try:
        display_df = display_df[base_cols + sportsbooks + stat_cols]
        print("✓ Column reordering successful")
        print(f"Final column order: {list(display_df.columns)}")
        print()
    except Exception as e:
        print(f"✗ Column reordering failed: {e}")
        print()
    
    # Show first few rows
    print("="*80)
    print("SAMPLE DATA (first 10 rows)")
    print("="*80)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.width', None)
    print(display_df.head(10))
    
else:
    print("WARNING: No rows were created!")
    print("This means no selections have odds from at least 2 sportsbooks.")
