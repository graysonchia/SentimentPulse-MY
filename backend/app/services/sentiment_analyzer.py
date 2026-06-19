import asyncio
from functools import lru_cache

from transformers import pipeline
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

vader = SentimentIntensityAnalyzer()


@lru_cache(maxsize=1)
def finbert_pipeline():
    return pipeline(
        "text-classification",
        model="ProsusAI/finbert",
        tokenizer="ProsusAI/finbert",
        truncation=True,
    )


def _label(score: float) -> str:
    if score >= 0.05:
        return "positive"
    if score <= -0.05:
        return "negative"
    return "neutral"


def analyze_sync(title: str, content: str) -> dict[str, float | str]:
    vader_score = vader.polarity_scores(f"{title}. {content}")["compound"]
    prediction = finbert_pipeline()(title[:2000])[0]
    raw_label = prediction["label"].lower()
    confidence = float(prediction["score"])
    finbert_score = confidence if raw_label == "positive" else -confidence if raw_label == "negative" else 0.0
    return {
        "vader_score": vader_score,
        "vader_label": _label(vader_score),
        "finbert_score": finbert_score,
        "finbert_label": raw_label,
    }


async def analyze_sentiment(title: str, content: str) -> dict[str, float | str]:
    return await asyncio.to_thread(analyze_sync, title, content)
