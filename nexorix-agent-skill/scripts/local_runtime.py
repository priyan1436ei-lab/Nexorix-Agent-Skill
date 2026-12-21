"""Minimal local runtime with explicit tools; no arbitrary shell execution."""
import argparse
import json
import sqlite3
from contextlib import closing
from pathlib import Path
from urllib.request import Request, urlopen

def local_chat(prompt, model="local"):
    request = Request("http://127.0.0.1:8080/v1/chat/completions",
        data=json.dumps({"model":model,"messages":[{"role":"user","content":prompt}]}).encode(),
        headers={"Content-Type":"application/json"})
    with urlopen(request, timeout=120) as response:
        return json.load(response)["choices"][0]["message"]["content"]

def safe_path(root, relative):
    root = Path(root).resolve()
    path = (root / relative).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Path outside authorized workspace")
    return path

def remember(db, key, value):
    # The SQLite transaction context commits or rolls back, but does not close.
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("CREATE TABLE IF NOT EXISTS memory (key TEXT PRIMARY KEY, value TEXT)")
        conn.execute("INSERT OR REPLACE INTO memory VALUES (?, ?)", (key,value))

def recall(db, key):
    # The SQLite transaction context commits or rolls back, but does not close.
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute("CREATE TABLE IF NOT EXISTS memory (key TEXT PRIMARY KEY, value TEXT)")
        row = conn.execute("SELECT value FROM memory WHERE key=?", (key,)).fetchone()
        return row[0] if row else None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt")
    args = parser.parse_args()
    print(local_chat(args.prompt))

if __name__ == "__main__":
    main()
