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

def main():
    df = pd.read_csv("consolidated_odds.csv")
    df = df[df["Source"] == "Polymarket"]
    
    # Calculate Implied Probability
    # Ensure Moneyline is numeric
    df["Moneyline"] = pd.to_numeric(df["Moneyline"], errors='coerce')
    df["Implied_Prob"] = df["Moneyline"].apply(calculate_implied_prob)
    
    print(f"Loaded {len(df)} Polymarket rows.")
    
    # 1. Correct Grouping (Sport, Event, Date)
    print("\n--- Correct Grouping (Sport, Event, Game_Date) ---")
    correct_vig = []
    for (sport, event, date), group in df.groupby(["Sport", "Event", "Game_Date"]):
        if len(group) >= 2:
            total_prob = group["Implied_Prob"].sum()
            vig = (total_prob - 1) * 100
            correct_vig.append(vig)
            
    if correct_vig:
        print(pd.Series(correct_vig).describe())
    else:
        print("No paired events found with correct grouping.")

    # 2. App.py Grouping (Sport, Event) - simulating the bug
    print("\n--- App.py Grouping (Sport, Event) - Ignoring Date ---")
    app_vig = []
    collisions = []
    
    for (sport, event), group in df.groupby(["Sport", "Event"]):
        if len(group) >= 2:
            total_prob = group["Implied_Prob"].sum()
            vig = (total_prob - 1) * 100
            app_vig.append(vig)
            
            if len(group) > 2:
                dates = group["Game_Date"].unique()
                collisions.append({
                    "Event": event,
                    "Count": len(group),
                    "UniqueDates": len(dates),
                    "Dates": str(dates),
                    "Vig": vig
                })
            
    if app_vig:
        print(pd.describe_option('display.float_format', '{:.4f}'.format))
        print(pd.Series(app_vig).describe())
    
    if collisions:
        print(f"\nFound {len(collisions)} collisions (Events with >2 rows):")
        pdf = pd.DataFrame(collisions).sort_values("Vig", ascending=False)
        print(pdf.head(20).to_string())
    else:
        print("\nNo collisions found.")

if __name__ == "__main__":
    main()
