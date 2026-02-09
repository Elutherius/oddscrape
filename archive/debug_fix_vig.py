
import pandas as pd
import numpy as np

DATA_FILE = "consolidated_odds.csv"

def calculate_implied_prob(odds):
    if pd.isna(odds): return np.nan
    if odds > 0: return 100 / (odds + 100)
    else: return -odds / (-odds + 100)

df = pd.read_csv(DATA_FILE)
# Filter for DraftKings to reduce noise
df = df[df["Source"] == "DraftKings"]

print(f"Total DraftKings rows: {len(df)}")

df["Implied_Prob"] = df["Moneyline"].apply(calculate_implied_prob)

# --- Apply Fix Logic ---
grouped = df.groupby(["Sport", "Event", "Source"])["Implied_Prob"]
vig_df = grouped.sum().reset_index()
counts = grouped.count().reset_index(name="Count")

# Merge count back
vig_df = pd.merge(vig_df, counts, on=["Sport", "Event", "Source"])

# Filter: Must have at least 2 outcomes to calculate valid vig
filtered_vig_df = vig_df[vig_df["Count"] >= 2]
    
filtered_vig_df["Vig_Pct"] = (filtered_vig_df["Implied_Prob"] - 1) * 100

print(f"\nOriginal breakdown of outcome counts:")
print(vig_df["Count"].value_counts())

print(f"\nAverage Vig after filtering: {filtered_vig_df['Vig_Pct'].mean():.2f}%")
print(f"Number of valid markets used: {len(filtered_vig_df)}")

print("\nSample Valid Vigs:")
print(filtered_vig_df.sort_values("Vig_Pct").head(10))
