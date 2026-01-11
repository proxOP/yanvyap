from pydantic import BaseModel
from typing import List, Optional

class NewsItem(BaseModel):
    title: str
    description: Optional[str]
    source: str

class Event(BaseModel):
    event_type: str
    entities: List[str]
    summary: str
    time_sensitivity: str

class Analysis(BaseModel):
    impact_score: float
    direction: str
    confidence: float
    rationale: str

class TradeIntent(BaseModel):
    symbol: str
    side: str
    quantity: int
