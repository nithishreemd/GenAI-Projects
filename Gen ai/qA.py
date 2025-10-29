from transformers import pipeline

# Load a QA pipeline
qa_model = pipeline("question-answering")

# Context and question
context = """
EPAM Systems is a global provider of software engineering and IT consulting services.
It was founded in 1993 and is headquartered in Newtown, Pennsylvania.
Arkadiy Dobkin is the CEO of EPAM Systems.
"""
question = "Who is the CEO of EPAM Systems?"

# Get answer
result = qa_model(question=question, context=context)
print(f"Answer: {result['answer']}")
