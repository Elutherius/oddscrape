def check_category():
    with open("pointsbet_home.html", "r", encoding="utf-8") as f:
        content = f.read()
    print("Homepage count:", content.count('data-category="oddsButton"'))
    
    with open("debug_nba_page.html", "r", encoding="utf-8") as f:
        content = f.read()
    print("NBA Page count:", content.count('data-category="oddsButton"'))

if __name__ == "__main__":
    check_category()
