from normalizer import normalize_event, normalize_team

def test_normalization():
    print("Testing Normalization...")
    
    # Teams
    assert normalize_team("Oklahoma City Thunder") == "OKC"
    assert normalize_team("NY Knicks") == "NYK"
    assert normalize_team("Dallas Mavericks") == "DAL"
    print("Teams: OK")
    
    # Events
    e1 = normalize_event("Oklahoma City Thunder vs Denver Nuggets")
    print(f"'{e1}'")
    assert e1 == "DEN vs OKC" or e1 == "OKC vs DEN"
    
    e2 = normalize_event("NY Knicks @ Boston Celtics")
    print(f"'{e2}'")
    assert e2 == "BOS vs NYK" or e2 == "NYK vs BOS"
    
    print("Events: OK")
    
    # Test new mappings
    assert normalize_team("ATLANTA") == "ATL"
    assert normalize_team("LOS ANGELES L") == "LAL"
    assert normalize_team("LOS ANGELES C") == "LAC"
    assert normalize_team("New York Knicks") == "NYK"
    assert normalize_team("NY Rangers") == "NYR"
    assert normalize_team("Florida Panthers") == "FLA"
    print("Extended/City Mappings: OK")

if __name__ == "__main__":
    test_normalization()
