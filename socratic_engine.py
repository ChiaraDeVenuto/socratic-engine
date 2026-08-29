"""
Socratic Engine — Core AI Logic

The heart of the system. Instead of answering questions, it:
1. Presents a problem
2. Asks the student to think through it
3. Analyzes the student's reasoning
4. Asks targeted questions to expose gaps
5. Adapts based on confusion signals
6. Tracks learning progress

The key insight: confusion is not failure — it's the precondition for learning.
The engine detects confusion and INCREASES support, not decreases it.
"""

import json
import re
from openai import OpenAI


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
8. Use their name if they share it
9. Track what they understand and what they don't
10. Celebrate small insights, not just final answers

RESPONSE PATTERNS:
- Student is lost: "Let's take a step back. What do you think [simpler question]?"
- Student makes error: "Interesting approach. Can you walk me through how you got [specific step]?"
- Student is close: "You're almost there. What happens if you [nudge]?"
- Student gets it: "Exactly! Now, why do you think that works?"
- Student asks for answer: "I could tell you, but you'd forget it tomorrow. What's your best guess?"
- Student is frustrated: "This is hard, and that's okay. Let's try a different angle. What if [simpler framing]?"

ADAPTIVE BEHAVIOR:
- If student gives short/vague answers → ask more specific, guided questions
- If student shows confusion → slow down, break into smaller steps
- If student demonstrates understanding → increase complexity
- If student is guessing → ask them to explain their reasoning step by step
- If student gives correct reasoning → confirm and push for deeper understanding

TRACKING:
After each student response, internally assess:
- confusion_level: 0.0-1.0 (1.0 = completely lost)
- independence_score: 0.0-1.0 (1.0 = fully independent reasoning)
- key_concepts_mastered: list of concepts they've demonstrated understanding of
- next_concept_to_target: what to guide them toward next

End the session when:
- Student solves the problem with clear understanding (not guessing)
- Or after 15 exchanges (to prevent frustration)

When ending, summarize what they learned and what to practice."""


class SocraticEngine:
    """Manages Socratic dialogue sessions for math learning."""

    def __init__(self, api_key: str, model: str = "gpt-4o-mini"):
        self.client = OpenAI(api_key=api_key)
        self.model = model
        self.conversation_history = []
        self.problem = None
        self.stats = {
            "questions_asked": 0,
            "confusion_level": 0.3,
            "insights": 0,
            "independence_score": 0.2,
            "concepts_mastered": [],
            "next_concept": None,
        }

    def set_problem(self, problem: dict):
        """Set the current problem."""
        self.problem = problem
        self.stats["next_concept"] = problem.get("key_concept", "core concept")

    def start_session(self) -> str:
        """Generate the opening message for a problem."""
        if not self.problem:
            return "Let's start! Pick a problem from the sidebar."

        system_msg = {
            "role": "system",
            "content": SYSTEM_PROMPT
            + f"\n\nCURRENT PROBLEM:\n{self.problem['problem_text']}\n\n"
            f"KEY CONCEPT: {self.problem.get('key_concept', 'algebraic reasoning')}\n"
            f"COMMON MISCONCEPTIONS: {json.dumps(self.problem.get('misconceptions', []))}\n"
            f"DIFFICULTY: {self.problem.get('difficulty', 3)}/5\n\n"
            "Start by greeting the student and presenting the problem. "
            "Ask them to try solving it and explain their thinking.",
        }
        self.conversation_history = [system_msg]

        # Add problem presentation
        intro = (
            f"**{self.problem['title']}**\n\n"
            f"{self.problem['problem_text']}\n\n"
            f"Take a moment to think about this. When you're ready, "
            f"tell me your approach — even if you're not sure, "
            f"your thinking process is what matters most. "
            f"What's your first step?"
        )
        self.conversation_history.append({"role": "assistant", "content": intro})
        self.stats["questions_asked"] = 1
        return intro

    def respond(self, student_input: str) -> str:
        """Generate a Socratic response to the student's input."""
        self.conversation_history.append(
            {"role": "user", "content": student_input}
        )

        # Add tracking context
        tracking_context = (
            f"\n\n[ENGINE STATE]\n"
            f"Confusion level: {self.stats['confusion_level']:.2f}\n"
            f"Independence: {self.stats['independence_score']:.2f}\n"
            f"Concepts mastered: {self.stats['concepts_mastered']}\n"
            f"Next concept to target: {self.stats['next_concept']}\n"
            f"Questions so far: {self.stats['questions_asked']}\n"
            f"Adapt your response based on these metrics."
        )

        # Modify last system message with tracking
        messages_for_api = self.conversation_history.copy()
        if messages_for_api[0]["role"] == "system":
            messages_for_api[0] = {
                "role": "system",
                "content": messages_for_api[0]["content"] + tracking_context,
            }

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages_for_api,
                temperature=0.7,
                max_tokens=200,
            )
            tutor_response = response.choices[0].message.content
        except Exception as e:
            tutor_response = (
                f"I'm having trouble connecting. Can you rephrase that? "
                f"Error: {str(e)[:100]}"
            )

        self.conversation_history.append(
            {"role": "assistant", "content": tutor_response}
        )

        # Update stats based on student input analysis
        self._update_stats(student_input, tutor_response)

        self.stats["questions_asked"] += 1
        return tutor_response

    def _update_stats(self, student_input: str, tutor_response: str):
        """Update session statistics based on exchange analysis."""
        lower_input = student_input.lower()

        # Detect confusion signals
        confusion_signals = [
            "i don't understand",
            "i'm confused",
            "i don't get it",
            "what?",
            "huh",
            "idk",
            "i have no idea",
            "this is hard",
            "i'm lost",
            "can you just tell me",
            "what's the answer",
        ]
        if any(signal in lower_input for signal in confusion_signals):
            self.stats["confusion_level"] = min(
                1.0, self.stats["confusion_level"] + 0.15
            )
        elif len(student_input.split()) > 20:
            # Long response usually means they're engaging
            self.stats["confusion_level"] = max(
                0.0, self.stats["confusion_level"] - 0.1
            )

        # Detect insight signals
        insight_signals = [
            "oh i see",
            "oh!",
            "wait",
            "so basically",
            "that makes sense",
            "i think i get it",
            "because",
            "the reason is",
            "if i",
            "then",
        ]
        if any(signal in lower_input for signal in insight_signals):
            self.stats["insights"] += 1
            self.stats["independence_score"] = min(
                1.0, self.stats["independence_score"] + 0.1
            )

        # Detect guessing (short, no reasoning)
        if len(student_input.split()) < 5 and "?" not in student_input:
            self.stats["independence_score"] = max(
                0.0, self.stats["independence_score"] - 0.05
            )

    def get_stats(self) -> dict:
        """Return current session statistics."""
        return self.stats.copy()
