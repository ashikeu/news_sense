from models.schemas import TrendingRequest, FactCheckRequest, SummarizeRequest
from agents.trending_agent import TrendingNewsAgent
from agents.fact_checker_agent import FactCheckerAgent
from agents.summarizer_agent import NewsSummarizerAgent
import logfire

class ConversationAgent:
    def __init__(self):
        self.trending_agent = TrendingNewsAgent()
        self.fact_checker = FactCheckerAgent()
        self.summarizer = NewsSummarizerAgent()

    def route(self, user_input: str):
        user_input_lower = user_input.lower()
        logfire.info("ConversationAgent received query", query=user_input)

        if "trending" in user_input_lower:
            topic = "ai" if "ai" in user_input_lower else "tech"
            return self.trending_agent.handle(TrendingRequest(topic=topic))

        elif "is" in user_input_lower or "did" in user_input_lower:
            return self.fact_checker.handle(FactCheckRequest(claim=user_input))

        elif "summarize" in user_input_lower:
            # Simulate pasted text
            article_text = user_input.replace("summarize", "").strip()
            return self.summarizer.handle(SummarizeRequest(article_text=article_text))

        else:
            return {"message": "Sorry, I didn’t understand. Try asking for trending news, verifying a claim, or summarizing an article."}
