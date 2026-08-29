# 🧠 Socratic Engine

**An AI tutor that teaches by asking, not telling.**

Built for [Rebuild the Classroom](https://unstop.com/hackathons/rebuild-the-classroom-lv8-tech) | LV8 Tech Hackathon

## Quick Start (3 options, all free)

### Option 1: Ollama (recommended, free)
```bash
# Install Ollama: https://ollama.com
ollama pull qwen2.5:3b
git clone https://github.com/ChiaraDeVenuto/socratic-engine.git
cd socratic-engine
pip install -r requirements.txt
streamlit run app.py
# Select "Ollama (free, local)" in sidebar
```

### Option 2: Demo mode (no API, no install)
```bash
git clone https://github.com/ChiaraDeVenuto/socratic-engine.git
cd socratic-engine
pip install -r requirements.txt
streamlit run app.py
# Select "Demo (no API)" in sidebar
```

### Option 3: OpenAI (paid)
```bash
git clone https://github.com/ChiaraDeVenuto/socratic-engine.git
cd socratic-engine
pip install -r requirements.txt
streamlit run app.py
# Select "OpenAI (paid)" and enter your API key
```

## What is this?

Most AI tutors give answers. Socratic Engine asks questions until you understand the concept yourself. It adapts in real-time — when you're confused, it slows down. When you're confident, it goes deeper.

**The core idea:** confusion is not failure. It's the precondition for learning.

## How It Works

1. Pick a topic (Algebra, Geometry, Word Problems, Functions)
2. Choose a problem
3. Start solving — explain your approach
4. The AI responds with questions, never answers
5. Track your progress — confusion level, independence score, insights

## Tech Stack

- **Frontend:** Streamlit
- **AI Engine:** Ollama (local/free), OpenAI (paid), or Demo (rule-based)
- **Language:** Python 3.10+

## Scoring Alignment

| Criterion | Points | How This Addresses It |
|-----------|--------|----------------------|
| Rethinking Engagement | 40 | Students actively reason instead of passively receiving answers |
| Educational Reasoning | 30 | Socratic method + productive failure + cognitive load theory |
| Technical Execution | 20 | Fully functional adaptive AI with real-time state tracking |
| Extensibility | 10 | Modular design — swap LLM, add subjects, integrate with LMS |

## License

MIT

---

*Chiara De Venuto | Rebuild the Classroom | LV8 Tech | August 2026*
