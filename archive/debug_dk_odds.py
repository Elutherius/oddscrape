import json

with open('draftkings_data/dk_all_sports.json', 'r') as f:
    data = json.load(f)

nba_data = data['NBA']
labels = nba_data['labels_found']
odds = nba_data['odds_found']

print(f"Total labels: {len(labels)}")
print(f"Total odds: {len(odds)}")
print()

# Skip first 3 labels (Spread, Total, Moneyline headers)
team_labels = labels[3:]
print(f"Team labels: {len(team_labels)}")
print()

# Group teams into pairs
teams_paired = []
for i in range(0, len(team_labels), 2):
    if i+1 < len(team_labels):
        teams_paired.append((team_labels[i], team_labels[i+1]))

print(f"Games found: {len(teams_paired)}")
print()

# Now let's see the odds distribution
print("Analyzing odds pattern:")
print("=" * 80)

for i, (away, home) in enumerate(teams_paired):
    start_idx = i * 6
    end_idx = start_idx + 6
    
    if end_idx <= len(odds):
        game_odds = odds[start_idx:end_idx]
        
        # Clean the unicode minus
        game_odds_clean = [o.replace('\u2212', '-') for o in game_odds]
        
        print(f"\nGame {i+1}: {away} @ {home}")
        print(f"  Odds indices [{start_idx}:{end_idx}]: {game_odds_clean}")
        print(f"  Pattern: [Spread_A, Total_A, ML_A, Spread_H, Total_H, ML_H]")
        print(f"  Away ML (idx {start_idx+2}): {game_odds_clean[2]}")
        print(f"  Home ML (idx {start_idx+5}): {game_odds_clean[5]}")
        
        # Check if both are favorites
        away_ml = game_odds_clean[2]
        home_ml = game_odds_clean[5]
        
        if away_ml.startswith('-') and home_ml.startswith('-'):
            print(f"  WARNING: Both teams are favorites!")
