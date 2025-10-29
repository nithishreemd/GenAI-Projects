from transformers import pipeline

# Load summarization pipeline
summarizer = pipeline("summarization")

text = """
Artificial intelligence is transforming industries worldwide by automating tasks, 
enhancing creativity, and providing data-driven insights. Generative AI models like GPT can 
write code, generate content, and even assist in decision-making processes.
"""

summary = summarizer(text, max_length=50, min_length=20, do_sample=False)
print(summary[0]['summary_text'])
