import random
from app.hf_agent import generator
from app.faq_index import faq_index

question_generation_prompt = """
You are helping to create test questions for an AI agent that answers questions about a data engineering course.
Based on the provided FAQ content, generate realistic questions that students might ask.
The questions should be natural and varied in style, and include both technical and general questions.
"""

def generate_questions(num_questions=5):
    prompts = [doc['content'] for doc in random.sample(faq_index, min(num_questions, len(faq_index)))]
    questions = []
    for p in prompts:
        prompt = f"{question_generation_prompt}\nFAQ content:\n{p}\nQuestion:"
        q = generator(prompt, max_new_tokens=50, do_sample=True)[0]["generated_text"]
        questions.append(q.strip().split("\n")[-1])
    return questions