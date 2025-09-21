def analyze_founders(bio_text: str) -> dict:
    """Analyze founder info from text"""
    score = 0
    remarks = []
    # Simple scoring example
    if "serial entrepreneur" in bio_text.lower():
        score += 20
        remarks.append("Experienced founder.")
    else:
        remarks.append("Founder's experience unknown or limited.")
    # Add more heuristics...
    return {"score": score, "remarks": remarks}

def analyze_problem_uniqueness(problem_text: str, competitor_names: list) -> dict:
    """Check problem uniqueness vs competitors"""
    uniqueness = True  # Placeholder, implement search/comparison logic
    remarks = []
    if any(c.lower() in problem_text.lower() for c in competitor_names):
        uniqueness = False
        remarks.append("Problem similar to known competitors")
    else:
        remarks.append("Problem appears unique")
    return {"unique": uniqueness, "remarks": remarks}

def summarize_investment(financial_text: str, ask_amount: float) -> dict:
    """Basic investment risk and ROI estimation"""
    risk = "Moderate"
    roi_estimate = ask_amount * 3  # Simple 3x return assumption
    remarks = []
    if "inflated market" in financial_text.lower():
        risk = "High"
        remarks.append("Market size may be overstated.")
    return {"risk": risk, "estimated_roi": roi_estimate, "remarks": remarks}
