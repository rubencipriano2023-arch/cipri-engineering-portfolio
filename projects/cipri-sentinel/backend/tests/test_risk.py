from app.risk import calculate_risk

def test_risk_is_bounded():
    score, level = calculate_risk(5, 1000, True, "production")
    assert score == 100.0
    assert level == "Critical"

def test_non_production_non_exposed_asset_scores_lower():
    score, level = calculate_risk(1, 0, False, "development")
    assert score == 8.0
    assert level == "Low"
