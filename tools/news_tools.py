import os
import random
from openai import OpenAI
from dotenv import load_dotenv
import logfire

logfire.configure()


load_dotenv()

client = OpenAI(api_key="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")

def get_trending_news(topic: str):
    sample_data = {
        "ai": ["Meta releases new LLM", "Elon Musk updates Grok AI", "Google DeepMind breakthrough"],
        "tech": ["Apple unveils new VR headset", "Microsoft acquires small AI startup"],
        "politics": ["Election campaigns heat up", "New climate bill proposed"],
        "finance": ["Stock markets rally", "Bitcoin reaches new highs"],
    }
    return sample_data.get(topic.lower(), random.sample(sum(sample_data.values(), []), 3))

def fact_check_claim(claim: str):
    prompt = f"""
    You are a fact-checking assistant. Verify the following claim using your knowledge cutoff and available context:

    Claim: {claim}

    Provide:
    - A clear verdict (True / False / Unverified)
    - 2–3 supporting pieces of evidence
    """

    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[{"role": "system", "content": "You are a fact-checking AI."},
                  {"role": "user", "content": prompt}],
        max_tokens=300
    )

    answer = response.choices[0].message.content.strip()
    verdict = "Unverified"
    evidence = [answer]

    if "true" in answer.lower():
        verdict = "True"
    elif "false" in answer.lower():
        verdict = "False"

    return verdict, evidence

def summarize_news(article_text: str):
    prompt = f"""
    Summarize the following news article into 3–5 bullet points:

    {article_text}
    """

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "system", "content": "You are a helpful news summarizer."},
                  {"role": "user", "content": prompt}],
        max_tokens=200
    )

    summary = response.choices[0].message.content.strip().split("\n")
    return [s.strip("•- ") for s in summary if s.strip()]
