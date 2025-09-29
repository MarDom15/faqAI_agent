# logger.py
import json
import secrets
from pathlib import Path
from datetime import datetime, timezone

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

def serializer(obj):
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")

def log_interaction(question, answer, source="user", context=None):
    ts = datetime.now(timezone.utc)
    rand_hex = secrets.token_hex(3)
    filename = f"faq_agent_{ts.strftime('%Y%m%d_%H%M%S')}_{rand_hex}.json"
    filepath = LOG_DIR / filename
    entry = {
        "timestamp": ts.isoformat(),
        "question": question,
        "answer": answer,
        "source": source,
        "context": context,
    }
    with open(filepath, "w", encoding="utf-8") as f_out:
        json.dump(entry, f_out, indent=2, default=serializer)
    return filepath
