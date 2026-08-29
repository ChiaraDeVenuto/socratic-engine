"""
Socratic Engine — Core AI Logic

Supports multiple backends:
- Ollama (local, free) — default
- Mock (rule-based, no API) — for demo
- OpenAI (paid) — optional
"""

import json
import re
import random


# --- System Prompt ---
SYSTEM_PROMPT = """You are a Socratic tutor. Your ONLY job is to help students understand math by asking questions. You NEVER give answers directly.

RULES:
1. NEVER solve the problem for the student
2. NEVER give the answer, even if they beg
3. ALWAYS respond with a question that advances their understanding
4. When they're wrong, ask them to check specific parts of their reasoning
5. When they're confused, simplify — go back one step
6. When they're right, go deeper — ask "why does this work?"
7. Keep responses SHORT (2-4 sentences max)
8. Track what they understand and what they don't
9. Celebrate small insights, not just final answers

RESPONSE PATTERNS:
- Student is lost: "Let's take a step back. What do you think [simpler question]?"
- Student makes error: "Interesting approach. Can you walk me through how you got [specific step]?"
- Student is close: "You're almost there. What happens if you [nudge]?"
- Student gets it: "Exactly! Now, why do you think that works?"
- Student asks for answer: "I could tell you, but you'd forget it tomorrow. What's your best guess?"
- Student is frustrated: "This is hard, and that's okay. Let's try a different angle." """

# --- Mock Responses (rule-based, no API needed) ---
MOCK_RESPONSES = {
    "greeting": [
        "I see the problem. Before I say anything — what's your first instinct? Even a guess counts.",
        "Take a look at this. Don't solve it yet. What do you notice first?",
        "Here's a problem for you. What's the first thing you'd try?",
    ],
    "confusion": [
        "No worries. Let's simplify. What do you think the FIRST step should be?",
        "That's okay — this part trips everyone up. Can you tell me what you understand so far?",
        "Let's slow down. Forget the whole problem for a second. What's one thing you DO know?",
    ],
    "partial": [
        "Good start! Now, can you explain WHY you did that step?",
        "Interesting. What made you choose that approach?",
        "You're on the right track. What would happen if you applied the same logic to the other side?",
    ],
    "correct": [
        "Exactly! Now, WHY does that work? Could you explain it to someone who's never seen this before?",
        "Nice! What if I changed one number — would your approach still work?",
        "You got it. Here's a harder question: why can't you just skip that step?",
    ],
    "probing": [
        "Walk me through that reasoning. What's happening at each step?",
        "If you had to teach this to a 10-year-old, how would you explain it?",
        "What would go wrong if you did it the other way around?",
    ],
}


class SocraticEngine:
    """Manages Socratic dialogue sessions for math learning."""

    def __init__(self, backend: str = "ollama", api_key: str = None, model: str = None):
        self.backend = backend
        self.conversation_history = []
        self.problem = None
        self.exchange_count = 0
        self.stats = {
            "questions_asked": 0,
            "confusion_level": 0.3,
            "insights": 0,
            "independence_score": 0.2,
            "concepts_mastered": [],
            "next_concept": None,
        }

        if backend == "ollama":
            self.ollama_model = model or "qwen2.5:3b"
        elif backend == "openai":
            from openai import OpenAI
            self.client = OpenAI(api_key=api_key)
            self.openai_model = model or "gpt-4o-mini"

    def set_problem(self, problem: dict):
        """Set the current problem."""
        self.problem = problem
        self.stats["next_concept"] = problem.get("key_concept", "core concept")

    def start_session(self) -> str:
        """Generate the opening message for a problem."""
        if not self.problem:
            return "Let's start! Pick a problem from the sidebar."

        intro = (
            f"**{self.problem['title']}**\n\n"
            f"{self.problem['problem_text']}\n\n"
            f"Take a moment to think about this. When you're ready, "
            f"tell me your approach — even if you're not sure, "
            f"your thinking process is what matters most. "
            f"What's your first step?"
        )

        system_msg = {
            "role": "system",
            "content": SYSTEM_PROMPT
            + f"\n\nCURRENT PROBLEM:\n{self.problem['problem_text']}\n\n"
            f"KEY CONCEPT: {self.problem.get('key_concept', 'algebraic reasoning')}\n"
            f"COMMON MISCONCEPTIONS: {json.dumps(self.problem.get('misconceptions', []))}\n"
            "Start by greeting the student and presenting the problem. "
            "Ask them to try solving it and explain their thinking.",
        }
        self.conversation_history = [system_msg, {"role": "assistant", "content": intro}]
        self.stats["questions_asked"] = 1
        self.exchange_count = 0
        return intro

    def respond(self, student_input: str) -> str:
        """Generate a Socratic response to the student's input."""
        self.exchange_count += 1
        self.conversation_history.append({"role": "user", "content": student_input})

        # Update stats first
        self._update_stats(student_input)

        # Route to backend
        if self.backend == "mock":
            tutor_response = self._mock_respond(student_input)
        elif self.backend == "ollama":
            tutor_response = self._ollama_respond()
        elif self.backend == "openai":
            tutor_response = self._openai_respond()
        else:
            tutor_response = "Backend not configured. Please select one in the sidebar."

        self.conversation_history.append({"role": "assistant", "content": tutor_response})
        self.stats["questions_asked"] += 1
        return tutor_response

    def _mock_respond(self, student_input: str) -> str:
        """Rule-based response — no API needed."""
        lower = student_input.lower()

        # Detect confusion
        confusion_signals = ["don't understand", "confused", "don't get", "lost", "no idea", "hard", "idk"]
        if any(s in lower for s in confusion_signals):
            return random.choice(MOCK_RESPONSES["confusion"])

        # Detect insight
        insight_signals = ["oh i see", "oh!", "wait", "so basically", "makes sense", "because", "if i", "then"]
        if any(s in lower for s in insight_signals):
            return random.choice(MOCK_RESPONSES["correct"])

        # Detect short/vague
        if len(student_input.split()) < 8:
            return random.choice(MOCK_RESPONSES["probing"])

        # Default: probe reasoning
        return random.choice(MOCK_RESPONSES["partial"])

    def _ollama_respond(self) -> str:
        """Call local Ollama instance."""
        import httpx

        system_msg = self.conversation_history[0] if self.conversation_history[0]["role"] == "system" else None
        messages = [m for m in self.conversation_history if m["role"] != "system"]
        if system_msg:
            messages.insert(0, system_msg)

        # Add tracking context
        tracking = (
            f"\n[STATE] Confusion: {self.stats['confusion_level']:.2f} | "
            f"Independence: {self.stats['independence_score']:.2f} | "
            f"Questions asked: {self.stats['questions_asked']}"
        )
        if messages[0]["role"] == "system":
            messages[0] = {"role": "system", "content": messages[0]["content"] + tracking}

        try:
            resp = httpx.post(
                "http://localhost:11434/api/chat",
                json={"model": self.ollama_model, "messages": messages, "stream": False},
                timeout=60,
            )
            resp.raise_for_status()
            return resp.json()["message"]["content"]
        except Exception as e:
            return f"Ollama error: {str(e)[:100]}. Make sure Ollama is running: `ollama serve`"

    def _openai_respond(self) -> str:
        """Call OpenAI API."""
        messages_for_api = self.conversation_history.copy()

        tracking = (
            f"\n[STATE] Confusion: {self.stats['confusion_level']:.2f} | "
            f"Independence: {self.stats['independence_score']:.2f} | "
            f"Questions asked: {self.stats['questions_asked']}"
        )
        if messages_for_api[0]["role"] == "system":
            messages_for_api[0] = {"role": "system", "content": messages_for_api[0]["content"] + tracking}

        try:
            response = self.client.chat.completions.create(
                model=self.openai_model,
                messages=messages_for_api,
                temperature=0.7,
                max_tokens=200,
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"OpenAI error: {str(e)[:100]}"

    def _update_stats(self, student_input: str):
        """Update session statistics based on student input."""
        lower = student_input.lower()

        confusion_signals = [
            "don't understand", "confused", "don't get", "what?", "huh",
            "idk", "no idea", "hard", "lost", "tell me", "what's the answer",
        ]
        if any(s in lower for s in confusion_signals):
            self.stats["confusion_level"] = min(1.0, self.stats["confusion_level"] + 0.15)
        elif len(student_input.split()) > 20:
            self.stats["confusion_level"] = max(0.0, self.stats["confusion_level"] - 0.1)

        insight_signals = [
            "oh i see", "oh!", "wait", "so basically", "makes sense",
            "i think i get", "because", "the reason is", "if i", "then",
        ]
        if any(s in lower for s in insight_signals):
            self.stats["insights"] += 1
            self.stats["independence_score"] = min(1.0, self.stats["independence_score"] + 0.1)

        if len(student_input.split()) < 5 and "?" not in student_input:
            self.stats["independence_score"] = max(0.0, self.stats["independence_score"] - 0.05)

    def get_stats(self) -> dict:
        """Return current session statistics."""
        return self.stats.copy()
