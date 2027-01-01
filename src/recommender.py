import json
import re
from pathlib import Path

CAREERS = json.loads((Path(__file__).parent / "data" / "careers.json").read_text(encoding="utf-8"))


def recommend(text, limit=3):
    """Return the careers whose keywords best match the text."""
    words = set(re.findall(r"[a-z+#]+", text.lower()))
    scored = [(len(words & set(c["keywords"])), c) for c in CAREERS]
    scored.sort(key=lambda item: item[0], reverse=True)
    return [c for score, c in scored if score > 0][:limit]
