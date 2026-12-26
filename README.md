# 🤖 Free AI Agent

**🚀 Live Demo:** https://ai-agent-cnzw.onrender.com

A free, open-source AI Agent with no API keys required. It routes your question to the right tool (Weather, Calculator, Currency, Dictionary, Wikipedia, Country Info, Jokes, Advice, Cat Facts, Museum Art) or falls back to FAQ semantic search. Includes a chat UI with **voice input** and **voice output** built into the browser.

## ✨ Features
- **Free Tools (No API Key):**
  - Weather (Open-Meteo)
  - Calculator
  - Currency Converter (Frankfurter)
  - Dictionary (Free Dictionary API)
  - Wikipedia Search
  - Country Info (REST Countries)
  - Jokes (Safe: Programming & Pun only)
  - Advice (Advice Slip)
  - Cat Facts (Cat Facts API)
  - Museum Art (Art Institute of Chicago)
- **FAQ Semantic Search:** Local embeddings (`BAAI/bge-small-en-v1.5`) + cosine similarity
- **Voice Input 🎤:** Browser Speech Recognition (Chrome / Edge / Safari)
- **Voice Output 🔊:** Browser Speech Synthesis (toggle on/off)
- **FastAPI Backend**
- **Dockerized & Cloud Ready**

## 🛠 Tech Stack
- Python 3.11
- FastAPI + Uvicorn
- FastEmbed (BAAI/bge-small-en-v1.5)
- Scikit-Learn (Cosine Similarity)
- NumPy
- Requests
- HTML / CSS / JavaScript (Web Speech API)
- Docker

## 📁 Project Structure
```text
ai-agent/
├── app.py             # FastAPI server + agent router
├── tools.py           # All free tool functions
├── faq.txt            # Knowledge base
├── index.html         # Chat UI with voice input/output
├── requirements.txt   # Python dependencies
├── Dockerfile         # Container config
└── README.md
