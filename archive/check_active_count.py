from pm_universe.gamma import GammaClient
from pm_universe.utils import RateLimiter
from collections import Counter

def check_active_categories():
    print("Checking categories of active Polymarket events...")
    with GammaClient(RateLimiter(5)) as gamma:
        try:
            events = gamma.fetch_all_events(
                page_size=500,
                active=True,
                closed=False,
                max_events=2000 
            )
            print(f"Retrieved {len(events)} active events.")
            
            categories = []
            for e in events:
                # Try to extract category similarly to runner.py
                cat = e.get("category")
                if not cat and e.get("tags"):
                    tags = e.get("tags")
                    if isinstance(tags, list) and len(tags) > 0:
                        first = tags[0]
                        if isinstance(first, dict):
                            cat = first.get("label") or first.get("slug")
                        elif isinstance(first, str):
                            cat = first
                categories.append(str(cat))
                
            counts = Counter(categories)
            for c, count in counts.most_common(20):
                print(f"{c}: {count}")
                    
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    check_active_categories()
