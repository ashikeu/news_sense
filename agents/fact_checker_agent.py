from models.schemas import FactCheckRequest, FactCheckResponse
from tools.news_tools import fact_check_claim
import logfire

class FactCheckerAgent:
    def handle(self, request: FactCheckRequest) -> FactCheckResponse:
        verdict, evidence = fact_check_claim(request.claim)
        logfire.info("FactCheckerAgent handled claim", claim=request.claim, verdict=verdict)
        return FactCheckResponse(claim=request.claim, verdict=verdict, evidence=evidence)
