import hashlib
import json
import os

import ollama

MODEL = "llama3.1:8b"
CACHE_PATH = "outputs/llm_cache.jsonl"
NUM_CTX = 8192


def _load_cache():
    cache = {}
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH) as f:
            for line in f:
                row = json.loads(line)
                cache[row["key"]] = row["response"]
    return cache


_cache = _load_cache()


def ask_llm(prompt, model=MODEL):
    key = hashlib.sha256((model + prompt).encode()).hexdigest()
    if key in _cache:
        return _cache[key]
    response = ollama.chat(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "num_ctx": NUM_CTX},
    )
    text = response["message"]["content"]
    _cache[key] = text
    with open(CACHE_PATH, "a") as f:
        f.write(json.dumps({"key": key, "response": text}) + "\n")
    return text
