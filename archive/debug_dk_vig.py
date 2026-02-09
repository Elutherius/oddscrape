
import pandas as pd
import numpy as np

DATA_FILE = "consolidated_odds.csv"

def calculate_implied_prob(odds):
    if pd.isna(odds): return np.nan
    if odds > 0: return 100 / (odds + 100)
    else: return -odds / (-odds + 100)

df = pd.read_csv(DATA_FILE)
dk_df = df[df["Source"] == "DraftKings"]

print(f"Total DraftKings rows: {len(dk_df)}")

# Check for events with missing selections
event_counts = dk_df.groupby("Event")["Selection"].count()
print("\nEvaluation of outcomes per event:")
print(event_counts.value_counts())

# Calculate Vig for DK
dk_df["Implied_Prob"] = dk_df["Moneyline"].apply(calculate_implied_prob)
vig_df = dk_df.groupby(["Event"])["Implied_Prob"].sum().reset_index()
vig_df["Vig_Pct"] = (vig_df["Implied_Prob"] - 1) * 100

print("\nSample Low Vig Events:")
print(vig_df.sort_values("Vig_Pct").head(10))

# Inspect a specific low vig event
low_vig_event = vig_df.sort_values("Vig_Pct").iloc[0]["Event"]
print(f"\nInspect {low_vig_event}:")
print(dk_df[dk_df["Event"] == low_vig_event])
