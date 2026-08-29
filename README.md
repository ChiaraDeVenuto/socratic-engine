# 🧠 Socratic Engine

**An AI tutor that teaches by asking, not telling.**

Built for [Rebuild the Classroom](https://unstop.com/hackathons/rebuild-the-classroom-lv8-tech) | LV8 Tech Hackathon

## Quick Start

```bash
git clone https://github.com/chiara-de-venuto/socratic-engine.git
cd socratic-engine
pip install -r requirements.txt
streamlit run app.py
```

Enter your OpenAI API key in the sidebar.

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
- **AI Engine:** OpenAI GPT-4o-mini (configurable)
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
