"""Transparent, deterministic prioritisation heuristic (not a vulnerability scanner)."""
def calculate_risk(criticality: int, vulnerability_count: int, internet_facing: bool, environment: str) -> tuple[float, str]:
    # Score combines business impact, known finding volume, and exposure context.
    impact = criticality / 5 * 40
    findings = min(vulnerability_count, 20) / 20 * 35
    exposure = 15 if internet_facing else 0
    production = 10 if environment.lower() == "production" else 0
    score = round(min(100.0, impact + findings + exposure + production), 1)
    level = "Critical" if score >= 80 else "High" if score >= 60 else "Medium" if score >= 35 else "Low"
    return score, level
