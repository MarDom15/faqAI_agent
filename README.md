# 🦾 AI Engineering Journey — Days 1 to 7

Welcome to my personal journey of learning **AI Engineering** step by step.  
This repository contains the code, experiments, and notes I built while following the course.  

---

## 📅 Progress Overview  

### 🚀 Day 1 — Environment Setup  
- Installed **Python 3.13** and created a virtual environment (`venv`).  
- Installed essential packages:  
  - `transformers` 🤗  
  - `huggingface_hub`  
  - `pydantic`, `pandas`, `tqdm`  
- Created a first test script to check that everything runs properly.  

---

### 🚀 Day 2 — First AI Agent  
- Built a simple **FAQ Agent** with hardcoded answers.  
- The agent could:  
  - Accept user input (`question`)  
  - Search through a small FAQ list  
  - Return a matching answer if found  

👉 This was the foundation for building smarter agents.  

---

### 🚀 Day 3 — Logging & Evaluation  
- Added a **logging system** that saves all interactions in JSON files.  
- Each log entry includes:  
  - `timestamp`  
  - `question`  
  - `answer`  
  - `source` (user or AI-generated)  
- Implemented a **basic evaluator** to check:  
  - If the answer is relevant  
  - If it contains references/citations  

---

### 🚀 Day 4 — AI-Generated Test Data  
- Extended the FAQ agent to **generate synthetic questions** using Hugging Face models.  
- Implemented `generate_questions()` to create realistic student-style queries.  
- Automated batch evaluation by running generated questions against the FAQ system.  

---

### 🚀 Day 5 — Hugging Face Integration  
- Connected the FAQ Agent to a Hugging Face **LLM** (`tiiuae/falcon-7b-instruct`).  
- Added pipeline for **text generation** with context from FAQ.  
- Now the agent can:  
  - Search FAQs  
  - Use AI to generate a more natural answer  
  - Log + evaluate the interaction automatically  

✅ **Example:**  
```text
Question: How do I install Kafka in Python?  
Answer: To install Kafka in Python, use `pip install kafka-python`. (source: faq1.md)
```

---

### 🚀 Day 6 — Streamlit App  
Today I made great progress with my **AI FAQ Agent** project:

✅ Integrated an interactive **Streamlit UI** 🎛️  
✅ Optimized the model by switching from **Falcon-7B** to **Falcon-RW-1B** ⚡  
✅ The agent can now efficiently answer questions from a **custom FAQ knowledge base** 📚  

This lighter model makes the app much more usable on my local machine.  
Next step: improve the interface and evaluate the agent with more real-world queries!

---

## 🚀 Demo App  
Here is a preview of the **Streamlit App**:

![Streamlit Demo](https://github.com/MarDom15/faqAI_agent/blob/main/streamlit.png?raw=true)

---

## 🛠️ Tech Stack  
- **Python 3.13**  
- **Transformers (Hugging Face 🤗)**  
- **Falcon 7B Instruct / Falcon RW 1B (LLM)**  
- **Streamlit** for UI  
- **Pydantic** for evaluation checks  
- **Pandas** for test data  
- **TQDM** for progress bars  

---

## 📂 Project Structure  
```
course/
├── app/
│   ├── hf_agent.py
│   ├── faq_index.py
│   ├── evaluator.py
│   ├── lloggeer.py
│   ├── main.py
│   └── streamlit_app.py
├── logs/            # stores interaction logs
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run  

### 1️⃣ Clone the repository  
```bash
git clone https://github.com/yourusername/aihero.git
cd aihero
```

### 2️⃣ Create a virtual environment & install requirements  
```bash
python -m venv .venv
# Mac/Linux
source .venv/bin/activate
# Windows
.venv\Scripts\activate

pip install -r requirements.txt
```

### 3️⃣ Run the CLI agent  
```bash
python app/main.py
```

### 4️⃣ Run the Streamlit app  
```bash
streamlit run app/streamlit_app.py
```

Ask questions interactively 🎤

---

## 📦 Requirements  
Dependencies used in this project (saved in `requirements.txt`):

```
transformers
huggingface_hub
torch
pydantic
pandas
tqdm
streamlit
```

Install them with:  
```bash
pip install -r requirements.txt
```

---

## ✅ Next Steps  
- Optimize performance (**GPU/Colab**)  
- Add **vector search** (e.g., FAISS or ChromaDB)  
- Expand FAQ dataset with real course questions  
- Improve evaluation with **GPT-based metrics**  

---

## 🌍 Follow My Journey  
I’m sharing my daily progress on **Twitter/X** with the hashtag **#AIAgent**.  
👉 Come follow along and build with me!  

---

## 📢 Connect with Me  
- 🐦 **Twitter**: [@TonPseudo](https://twitter.com/martialdomche)
- 💼 **GitHub**: [TonPseudo](https://github.com/MarDom15)
- 📧 **Gmail**: [ton.email@gmail.com](mailto:mdomche.email@gmail.com)
