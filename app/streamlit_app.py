import streamlit as st
import requests
import os
from faq_index import search_faq
from evaluator import simple_evaluator
from lloggeer import log_interaction

# Hugging Face Inference API
HF_API_KEY = os.getenv("HF_API_KEY")  # mets ta clé HF ici ou via .env
API_URL = "https://api-inference.huggingface.co/models/tiiuae/falcon-7b-instruct"
headers = {"Authorization": f"Bearer {HF_API_KEY}"}

def query_hf(payload):
    response = requests.post(API_URL, headers=headers, json=payload)
    return response.json()

def answer_question(question):
    results = search_faq(question)
    if results:
        context = "\n".join([f"{r['content']} (source: {r['filename']})" for r in results])
    else:
        context = "No relevant FAQ found."
    
    prompt = f"Use the FAQ context to answer the question.\n\nContext:\n{context}\n\nQuestion: {question}\nAnswer:"
    output = query_hf({"inputs": prompt})
    
    try:
        generated_text = output[0]["generated_text"]
    except:
        generated_text = "Error with Hugging Face API."
    
    return generated_text, context

# --- Streamlit UI ---
st.title("🤖 HF FAQ Agent with Streamlit")
st.write("Ask any question about the course FAQ!")

question = st.text_input("Your Question:")
if question:
    answer, context = answer_question(question)
    
    st.subheader("Answer")
    st.write(answer)
    
    st.subheader("Context")
    st.write(context)
    
    # Evaluation
    evaluation = simple_evaluator(question, answer, context)
    st.subheader("Evaluation")
    st.json(evaluation.dict())
    
    # Logging
    log_file = log_interaction(question, answer, context=context)
    st.success(f"Logged to {log_file}")
