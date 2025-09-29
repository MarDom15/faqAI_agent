# faq_index.py
faq_index = [
    {"filename": "faq1.md", "content": "To install Kafka in Python, use pip install kafka-python."},
    {"filename": "faq2.md", "content": "You can join late and still get a certificate if you finish the capstone projects."},
    {"filename": "faq3.md", "content": "Docker on Windows can be installed via Docker Desktop."},
]

def search_faq(query, num_results=5):
    query_lower = query.lower()
    results = []
    for doc in faq_index:
        if any(word in doc["content"].lower() for word in query_lower.split() if len(word) > 2):
            results.append(doc)
    return results[:num_results]
