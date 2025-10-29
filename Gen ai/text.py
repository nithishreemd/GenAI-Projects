from transformers import pipeline

# Load a text-generation pipeline
generator = pipeline("text-generation", model="gpt2")

# Input prompt
prompt = "Generative AI will transform the future by"

# Generate text
result = generator(prompt, max_length=60, num_return_sequences=1)

# Print output
print(result[0]['generated_text'])
