from models.schemas import SummarizeRequest, SummarizeResponse
from tools.news_tools import summarize_news
import logfire

class NewsSummarizerAgent:
    def handle(self, request: SummarizeRequest) -> SummarizeResponse:
        summary = summarize_news(request.article_text)
        logfire.info("NewsSummarizerAgent summarized article", length=len(summary))
        return SummarizeResponse(summary=summary)
