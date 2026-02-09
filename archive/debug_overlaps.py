import pandas as pd

df = pd.read_csv("consolidated_odds.csv")
print(f"Total Rows: {len(df)}")

# Group by Event and Game_Date, count unique Sources
grouped = df.groupby(["Sport", "Event", "Game_Date"])["Source"].nunique().reset_index(name="Source_Count")

# Filter for overlaps
overlaps = grouped[grouped["Source_Count"] > 1]
print(f"\nEvents with >1 Source: {len(overlaps)}")
print(overlaps.head(20))

if not overlaps.empty:
    print("\nSample Overlap:")
    sample = overlaps.iloc[0]
    print(df[(df["Event"] == sample["Event"]) & (df["Game_Date"] == sample["Game_Date"])])
