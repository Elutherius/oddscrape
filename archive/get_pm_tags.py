from pm_universe.gamma import GammaClient
from pm_universe.utils import RateLimiter

def list_tags():
    print("Fetching Polymarket tags...")
    with GammaClient(RateLimiter(2)) as gamma:
        try:
            tags = gamma.fetch_tags()
            print(f"Retrieved {len(tags)} tags.")
            
            for t in tags:
                print(f"ID: {t.get('id')} | Label: {t.get('label')} | Slug: {t.get('slug')}")
                    
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    list_tags()
