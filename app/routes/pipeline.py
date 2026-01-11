from fastapi import APIRouter
from app.services.news import fetch_news
from app.agents.journalist import journalist_agent
from app.agents.analyst import analyst_agent
from app.agents.decision_gate import decision_gate
from app.services.broker import place_order

router = APIRouter()

@router.get("/run")
def run_pipeline():
    results = []
    articles = fetch_news()

    for article in articles:
        event = journalist_agent(article)
        analysis = analyst_agent(event)
        trade = decision_gate(analysis)

        if trade:
            order = place_order(trade)
            results.append(order)

    return {"executed_trades": results}
