from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from fastembed import TextEmbedding
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import re

import tools

# Load FAQ knowledge base
with open("faq.txt", "r") as file:
    content = file.read()
    documents = [line.strip() for line in content.split("\n") if line.strip()]

# Load local embedding model
model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
doc_embeddings = np.array(list(model.embed(documents)))

app = FastAPI(title="Free AI Agent")

class Question(BaseModel):
    question: str

def faq_search(query: str):
    q_embedding = np.array(list(model.embed([query]))[0])
    scores = cosine_similarity([q_embedding], doc_embeddings)[0]
    best_index = np.argmax(scores)
    return documents[best_index], round(float(scores[best_index]), 4)

def route(question: str):
    q = question.lower().strip()

    # 1. Weather
    m = re.search(r"weather (?:in|for|of)?\s*([a-zA-Z\s]+)", q)
    if "weather" in q:
        city = m.group(1).strip() if m else "Kabul"
        return tools.get_weather(city), "Weather Tool"

    # 2. Calculator
    if re.fullmatch(r"[0-9+\-*/(). %^]+", q):
        return tools.calculator(q), "Calculator Tool"

    # 3. Currency (supports "$100 to euro", "convert 100 USD to EUR")
    m = re.search(r"(?:convert\s+)?\$?([0-9.]+)\s*(?:usd|dollars?)?\s*(?:to|in|into)\s*([a-z]{3})", q)
    if m:
        return tools.convert_currency(float(m.group(1)), "USD", m.group(2)), "Currency Tool"

    # 4. Dictionary
    m = re.search(r"define\s+([a-zA-Z]+)", q)
    if m:
        return tools.define_word(m.group(1)), "Dictionary Tool"

    # 5. Wikipedia
    m = re.search(r"(?:who is|what is|wiki|wikipedia)\s+(.+)", q)
    if m and ("wiki" in q or "who is" in q or "what is" in q):
        return tools.wikipedia_summary(m.group(1)), "Wikipedia Tool"

    # 6. Country
    m = re.search(r"(?:population of|capital of|country)\s+(.+)", q)
    if m:
        return tools.country_info(m.group(1)), "Country Tool"

    # 7. Joke
    if "joke" in q:
        return tools.get_joke(), "Joke Tool"

    # 8. Advice
    if "advice" in q:
        return tools.get_advice(), "Advice Tool"

    # 9. Cat fact
    if "cat fact" in q or ("cat" in q and "fact" in q):
        return tools.get_cat_fact(), "Cat Fact Tool"

    # 10. Art
    if "art" in q or "painting" in q:
        m = re.search(r"(?:art|painting)\s+(.+)", q)
        topic = m.group(1) if m else "sunflowers"
        return tools.search_art(topic), "Museum Art Tool"

    # 11. FAQ fallback
    answer, conf = faq_search(question)
    return answer, f"FAQ Search (confidence {conf})"

@app.get("/", response_class=HTMLResponse)
def home():
    with open("index.html") as f:
        return f.read()

@app.post("/ask")
def ask_question(query: Question):
    answer, tool_used = route(query.question)
    return {
        "question": query.question,
        "answer": answer,
        "tool": tool_used
    }
