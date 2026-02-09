
import pandas as pd
import glob
import os
import sys
from datetime import datetime
from normalizer import normalize_event, normalize_team
from utils.odds_conversion import prob_to_moneyline

# --- Configuration ---
POLYMARKET_PRICES_FILE = "data/prices/latest.csv"
POLYMARKET_MARKETS_DIR = "data/markets"

def process_polymarket_debug():
    """Reads Polymarket markets and prices and standardizes them with DEBUG prints."""
    print("\n--- Processing Polymarket (DEBUG MODE) ---")
    # market_files = sorted(glob.glob(os.path.join(POLYMARKET_MARKETS_DIR, "markets_*.csv")), reverse=True)[:3]
    market_files = [os.path.join(POLYMARKET_MARKETS_DIR, "markets_2026-02-08.csv")]
    print(f"DEBUG: Found market files: {market_files}")
    
    if not market_files:
        print("No Polymarket markets file found.")
        return pd.DataFrame()
        
    try:
        dfs = []
        for mf in market_files:
            try:
                print(f"DEBUG: Reading {mf}...")
                df = pd.read_csv(mf, dtype={'market_id': str})
                print(f"DEBUG: Read {len(df)} rows from {mf}")
                if len(df) > 0:
                    print(f"DEBUG: Sample columns: {list(df.columns)}")
                dfs.append(df)
            except Exception as e:
                print(f"Error reading {mf}: {e}")
        
        if not dfs: 
            print("DEBUG: No dataframes loaded.")
            return pd.DataFrame()
        
        df_markets = pd.concat(dfs, ignore_index=True).drop_duplicates(subset=["market_id"], keep="last")
        print(f"Loaded {len(df_markets)} unique markets.")

        # DEBUG: Check for ACTIVE markets
        print("DEBUG: analyzing 'active' status...")
        active_markets = df_markets[df_markets['active'] == True]
        print(f"DEBUG: Found {len(active_markets)} active markets.")
        
        if not active_markets.empty:
            print("DEBUG: Active markets by category:")
            print(active_markets['category'].value_counts().head(20))
            
            # Check for NBA/NFL in active markets
            nba_active = active_markets[active_markets['slug'].str.contains("nba", case=False)]
            print(f"DEBUG: Active NBA markets: {len(nba_active)}")
            if len(nba_active) > 0:
                 print(nba_active[['slug', 'question', 'end_date_utc']].head(10))


        if not os.path.exists(POLYMARKET_PRICES_FILE):
             print(f"No Polymarket prices file at {POLYMARKET_PRICES_FILE}")
             return pd.DataFrame()

        print(f"DEBUG: Reading prices from {POLYMARKET_PRICES_FILE}...")
        df_prices = pd.read_csv(POLYMARKET_PRICES_FILE, dtype={'market_id': str})
        print(f"DEBUG: Read {len(df_prices)} rows from prices file.")

        merged = pd.merge(df_prices, df_markets, on="market_id", suffixes=('_price', '_market'))
        print(f"DEBUG: Merged dataframe has {len(merged)} rows.")
        
        if len(merged) == 0:
            print("DEBUG: Merge resulted in 0 rows. Checking market_ids...")
            if len(df_markets) > 0 and len(df_prices) > 0:
                print(f"Sample Market IDs (Marketing): {df_markets['market_id'].head().tolist()}")
                print(f"Sample Market IDs (Prices): {df_prices['market_id'].head().tolist()}")
            return pd.DataFrame()
            
        print(f"DEBUG: Merged dataframe has {len(merged)} rows.")
        vs_in_merged = merged[merged['slug_market'].str.contains("vs", na=False)].shape[0]
        print(f"DEBUG: Merged rows with 'vs' in slug: {vs_in_merged}")


        # We need to pivot outcomes to event rows
        events_map = {}
        
        sports_keywords = ["nba", "nfl", "nhl", "mlb", "soccer", "tennis", "ufc", "boxing", "f1", "golf"]
        fetch_time = datetime.now().isoformat()
        
        dropped_stats = {
            "non_sport": 0,
            "no_event": 0,
            "bad_price": 0,
            "bad_teams": 0
        }

        print("DEBUG: Starting row iteration...")
        debug_rows_printed = 0
        
        for idx, row in merged.iterrows():
            def get_col(candidates):
                for c in candidates:
                    if c in row and pd.notna(row[c]):
                        return str(row[c])
                return ""

            category = get_col(["category", "category_market", "category_price"]).lower()
            slug = get_col(["slug_market", "slug_price", "slug"]).lower()
            question = get_col(["question_market", "question_price", "question"]).lower()
            
            try:
                ed = datetime.fromisoformat(end_date_str.replace("Z", "+00:00")).replace(tzinfo=None)
            except:
                continue

            # Focus on THIS WEEK (Feb 8 - Feb 15, 2026)
            target_start = datetime(2026, 2, 8)
            target_end = datetime(2026, 2, 15)
            
            if target_start <= ed <= target_end:
                 # Check if it's NBA/NFL/Sports
                 if "nba" in slug or "nfl" in slug or category.lower() == "sports":
                     if debug_rows_printed < 50:
                         print(f"DEBUG: Found UPCOMING SPORT row: Date={ed.date()} Slug='{slug}' | Question='{question}'")
                         debug_rows_printed += 1
            
            # Filter
            text_to_check = f"{category} {slug} {question}"
            is_sport = any(k in text_to_check for k in sports_keywords) or category == "sports"
            if not is_sport:
                dropped_stats["non_sport"] += 1
                if debug_rows_printed < 5:
                    print(f"DEBUG: Dropped non-sport: {slug} | Category: {category}")
                    debug_rows_printed += 1
                continue
            
            # Normalization
            slug_clean = slug.replace("slug_market", "").replace("slug_price", "")
            event = normalize_event(slug_clean)
            if not event or event == "" or (" vs " not in event and " vs " not in slug_clean.replace("-", " ")):
                 e2 = normalize_event(question)
                 if e2: event = e2
            
            if not event or " vs " not in event: 
                dropped_stats["no_event"] += 1
                if debug_rows_printed < 20: # Increased limit
                    print(f"DEBUG: Dropped no_event: Slug='{slug}' | Question='{question}' | Event='{event}'")
                    debug_rows_printed += 1
                continue # Skip if we can't identify the matchup

            # Date
            game_date = str(row.get("open_time", row.get("start_date", fetch_time)))
            
            # Price
            try:
                mid_price = float(row["mid"])
                moneyline = prob_to_moneyline(mid_price)
                if moneyline is None or abs(moneyline) > 10000: 
                    dropped_stats["bad_price"] += 1
                    continue
            except: 
                dropped_stats["bad_price"] += 1
                continue

            # Debug "vs" rows
            if "vs" in slug and debug_rows_printed < 50:
                 print(f"DEBUG: Processing 'vs' row: Slug='{slug}' | Event='{event}' | Selection='{selection}' | Moneyline='{moneyline}'")

            selection = row.get("outcome", "")
            
            # Store in map
            sport_label = "Sports"
            if "nba" in text_to_check: sport_label = "NBA"
            elif "nfl" in text_to_check: sport_label = "NFL"
            elif "nhl" in text_to_check: sport_label = "NHL"
            
            key = (sport_label, event, game_date)
            if key not in events_map:
                parts = event.split(" vs ")
                if len(parts) < 2:
                    print(f"DEBUG: 'vs' row skipped (split failed): Event='{event}'")
                    continue

                events_map[key] = {
                    "Sport": sport_label,
                    "Game_Date": game_date,
                    "Event": event,
                    "BetType": "Moneyline",
                    "HomeTeam": parts[1] if len(parts)>1 else "Unknown", 
                    "AwayTeam": parts[0] if len(parts)>1 else "Unknown",
                    "HomeOdds": None,
                    "AwayOdds": None,
                    "Is_Live": False,
                    "Fetched_At": fetch_time
                }
            
            entry = events_map[key]
            
            # Map Selection to Home/Away
            norm_sel = normalize_team(selection)
            norm_home = normalize_team(entry["HomeTeam"])
            norm_away = normalize_team(entry["AwayTeam"])
            
            if not norm_home or not norm_away:
                dropped_stats["bad_teams"] += 1
                # print(f"DEBUG: Dropped bad teams: {entry['HomeTeam']} / {entry['AwayTeam']}")
                continue
                
            if norm_sel == norm_home:
                entry["HomeOdds"] = moneyline
            elif norm_sel == norm_away:
                entry["AwayOdds"] = moneyline
            elif selection.lower() == "yes":
                pass
        
        print(f"DEBUG: Dropped Stats: {dropped_stats}")

        # Flatten map
        rows = []
        for v in events_map.values():
            if v["HomeOdds"] and v["AwayOdds"]:
                rows.append(v)
        
        print(f"Polymarket: Extracted {len(rows)} matchups.")
        return pd.DataFrame(rows)

    except Exception as e:
        print(f"Error processing Polymarket data: {e}")
        import traceback
        traceback.print_exc()
        return pd.DataFrame()

if __name__ == "__main__":
    df = process_polymarket_debug()
    print("\nFinal Result:")
    print(df)
