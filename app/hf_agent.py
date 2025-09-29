# hf_agent.py
import os
from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline
from faq_index import search_faq
#from app.faq_index import search_faq

# Hugging Face config
os.environ["HF_API_KEY"] = "YOUR_HF_API_KEY"
MODEL_NAME = "tiiuae/falcon-rw-1b"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME, device_map="auto")
generator = pipeline("text-generation", model=model, tokenizer=tokenizer, max_new_tokens=50)

def answer_question(question):
    results = search_faq(question)
    if results:
        context = "\n".join([f"{r['content']} (source: {r['filename']})" for r in results])
    else:
        context = "No relevant FAQ found. Use your knowledge to answer the question."
    prompt = f"Use the FAQ context to answer the question.\n\nContext:\n{context}\n\nQuestion: {question}\nAnswer:"
    output = generator(prompt, max_new_tokens=200, do_sample=True)[0]["generated_text"]
    return output, context
