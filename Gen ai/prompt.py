from transformers import pipeline

# Load sentiment-analysis model
sentiment_model = pipeline("sentiment-analysis")

texts = [
    "I am nervous about my EPAM assessment",
    "I am excited to start learning GenAI",
    "Today is an average day"
]

results = sentiment_model(texts)
for text, res in zip(texts, results):
    print(f"Text: {text} → Sentiment: {res['label']}, Score: {res['score']:.2f}")

