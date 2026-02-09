import pandas as pd
import os

def check_results():
    if os.path.exists("consolidated_odds.csv"):
        df = pd.read_csv("consolidated_odds.csv")
        print("--- Consolidated Odds Sources ---")
        if "Source" in df.columns:
            print(df["Source"].value_counts())
        else:
            print("Source column missing!")
            
    if os.path.exists("cross_bets_matrix.csv"):
        df_matrix = pd.read_csv("cross_bets_matrix.csv")
        print("\n--- Cross Bets Matrix ---")
        print(f"Total Rows: {len(df_matrix)}")
        print("Columns:", df_matrix.columns.tolist())
        # Check if spread > 0
        if "Spread" in df_matrix.columns:
            print(f"Min Spread: {df_matrix['Spread'].min()}")
            print(f"Max Spread: {df_matrix['Spread'].max()}")
            print(f"Zero Spread Rows: {len(df_matrix[df_matrix['Spread'] == 0])}")

if __name__ == "__main__":
    check_results()
