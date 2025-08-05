from pydantic import BaseModel
from typing import List, Optional

class TrendingRequest(BaseModel):
    topic: str

class TrendingResponse(BaseModel):
    topic: str
    headlines: List[str]

class FactCheckRequest(BaseModel):
    claim: str

class FactCheckResponse(BaseModel):
    claim: str
    verdict: str
    evidence: List[str]

class SummarizeRequest(BaseModel):
    article_text: str

class SummarizeResponse(BaseModel):
    summary: List[str]

class AgentLog(BaseModel):
    agent: str
    action: str
    details: dict
