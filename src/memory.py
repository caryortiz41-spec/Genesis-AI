"""Read-only retrieval from a local, user-maintained memory store."""
import re
import sqlite3
from pathlib import Path

STOP = {'the','and','for','with','this','that','should','can','you','your','my','our','how','what','about','add','setup'}

def tokens(text):
    return set(re.findall(r'[a-z0-9]+', text.lower())) - STOP

def retrieve(path, query, limit=4):
    """Return bounded, relevant facts; never write or invent memories."""
    if not isinstance(query, str) or not 1 <= limit <= 8:
        return []
    terms = tokens(query)
    if not terms:
        return []
    with sqlite3.connect(Path(path).resolve().as_uri() + '?mode=ro', uri=True) as db:
        rows = db.execute('SELECT id,topic,content,source FROM facts').fetchall()
    ranked = []
    for key, topic, content, source in rows:
        score = 3 * len(terms & tokens(topic)) + len(terms & tokens(content))
        if score:
            ranked.append((score, key, content[:1500], source[:200]))
    ranked.sort(key=lambda row: (-row[0], row[1]))
    return [{'id':key,'content':content,'source':source} for _,key,content,source in ranked[:limit]]
