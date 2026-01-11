from app.models import Event

def journalist_agent(article) -> Event:
    return Event(
        event_type="macro",
        entities=["MARKET"],
        summary=article.get("title", ""),
        time_sensitivity="high"
    )
