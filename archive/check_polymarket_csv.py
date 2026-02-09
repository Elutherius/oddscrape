import pandas as pd
import os

def check_poly():
    f = "data/prices/latest.csv"
    if not os.path.exists(f):
        print(f"{f} not found.")
        return
        
    print(f"Reading {f}...")
    df = pd.read_csv(f, dtype=str)
    print(f"Total rows: {len(df)}")
    print("Columns:", df.columns.tolist())
    
    # Check for non-empty mid
    df_priced = df[df['mid'].notna() & (df['mid'] != '')]
    print(f"Rows with price (mid): {len(df_priced)}")
    
    if not df_priced.empty:
        print("\nSample priced rows:")
        print(df_priced[['slug', 'question', 'outcome', 'mid', 'active', 'status']].head())
        
        # Check if they are sports
        sports = df_priced[df_priced['slug'].str.contains('nba|nfl|nhl|soccer|sport', case=False, na=False)]
        print(f"\nPriced Sports rows: {len(sports)}")
        if not sports.empty:
            print(sports[['slug', 'mid']].head())
    else:
        print("No priced rows found!")

if __name__ == "__main__":
    check_poly()
