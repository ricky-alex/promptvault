"""Sentiment analysis prompt template."""

PROMPT = """
Analyze sentiment: {text}
Response: {{"sentiment": "positive/negative/neutral", "confidence": 0.0-1.0}}
"""

print(PROMPT.format(text="This is amazing!"))
