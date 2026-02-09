import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("consolidated_odds.csv")

# Convert types
df["Moneyline"] = pd.to_numeric(df["Moneyline"], errors='coerce')
df["Game_Date"] = pd.to_datetime(df["Game_Date"], errors='coerce')

print("=" * 80)
print("UNIQUE SOURCES (Sportsbooks):")
print("=" * 80)
sources = sorted([str(s) for s in df["Source"].unique() if pd.notna(s)])
print(sources)
print()

print("=" * 80)
print("SAMPLE OF DATA:")
print("=" * 80)
print(df[["Sport", "Event", "Source", "Selection", "Moneyline"]].head(20))
print()

print("=" * 80)
print("UNIQUE SELECTIONS (first 30):")
print("=" * 80)
selections = sorted([str(s) for s in df["Selection"].unique() if pd.notna(s)])
print(selections[:30])
print()

print("=" * 80)
print("TESTING ROW BUILDING LOGIC:")
print("=" * 80)

# Get unique sportsbooks
sportsbooks = sorted([str(s) for s in df["Source"].unique() if pd.notna(s)])
print(f"Sportsbooks: {sportsbooks}")
print()

# Build one row as example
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
        if len(odds_values) >= 2:
            row["Best_Odds"] = max(odds_values)
            row["Spread"] = max(odds_values) - min(odds_values)
            row["Books"] = len(odds_values)
            rows.append(row)
    
    # Only process first event for debugging
    break

# Create dataframe
display_df = pd.DataFrame(rows)
print(f"Columns in built dataframe: {list(display_df.columns)}")
print()
print("Sample rows:")
print(display_df)
