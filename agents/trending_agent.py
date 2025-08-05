from models.schemas import TrendingRequest, TrendingResponse
from tools.news_tools import get_trending_news
import logfire

class TrendingNewsAgent:
    def handle(self, request: TrendingRequest) -> TrendingResponse:
        headlines = get_trending_news(request.topic)
        logfire.info("TrendingNewsAgent handled request", topic=request.topic, headlines=headlines)
        return TrendingResponse(topic=request.topic, headlines=headlines)
