from app.models import Analysis

def analyst_agent(event) -> Analysis:
    return Analysis(
        impact_score=0.7,
        direction="bearish",
        confidence=0.8,
        rationale=f"Market reaction expected due to: {event.summary}"
    )
