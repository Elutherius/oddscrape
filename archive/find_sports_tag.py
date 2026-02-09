from pm_universe.gamma import GammaClient
from pm_universe.utils import RateLimiter

with GammaClient(RateLimiter(2)) as gamma:
    tags = gamma.fetch_tags()
    print(f"Total tags: {len(tags)}")
    for t in tags:
        label = t.get("label", "")
        slug = t.get("slug", "")
        if "sport" in label.lower() or "sport" in slug.lower():
            print(f"Found: {t}")
