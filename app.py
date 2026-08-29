"""
Socratic Engine — An AI tutor that teaches by asking, not telling.

Instead of explaining answers, it guides students to discover understanding
through targeted questions. Adapts in real-time to confusion signals.

Built for: Rebuild the Classroom | LV8 Tech Hackathon
Author: Chiara De Venuto
"""

import streamlit as st
from socratic_engine import SocraticEngine
from problems import PROBLEMS

# --- Page Config ---
st.set_page_config(
    page_title="Socratic Engine",
    page_icon="🧠",
    layout="centered",
)

# --- Session State Init ---
if "engine" not in st.session_state:
    st.session_state.engine = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_problem" not in st.session_state:
    st.session_state.current_problem = None
if "session_log" not in st.session_state:
    st.session_state.session_log = []

# --- Sidebar ---
with st.sidebar:
    st.markdown("## 🧠 Socratic Engine")
    st.markdown("*An AI tutor that teaches by asking, not telling.*")
    st.divider()

    # API Key
    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        help="Required. Your key is processed locally and never stored.",
    )

    # Model selection
    model = st.selectbox(
        "Model",
        ["gpt-4o-mini", "gpt-4o", "gpt-3.5-turbo"],
        index=0,
    )

    st.divider()

    # Topic selection
    topic = st.selectbox(
        "Choose a topic",
        list(PROBLEMS.keys()),
    )

    st.divider()

    # Session stats
    if st.session_state.engine:
        stats = st.session_state.engine.get_stats()
        st.markdown("### 📊 Session Stats")
        st.metric("Questions Asked", stats["questions_asked"])
        st.metric("Confusion Level", f"{stats['confusion_level']:.0%}")
        st.metric("Insights Gained", stats["insights"])
        if stats["questions_asked"] > 0:
            st.metric(
                "Independence Score",
                f"{stats['independence_score']:.0%}",
                help="How much the student figured out on their own",
            )

    st.divider()
    if st.button("🔄 New Session", use_container_width=True):
        st.session_state.engine = None
        st.session_state.messages = []
        st.session_state.current_problem = None
        st.session_state.session_log = []
        st.rerun()

# --- Main Area ---
st.title("🧠 Socratic Engine")
st.caption("An AI tutor that teaches by asking, not telling.")

# --- No API Key Warning ---
if not api_key:
    st.info(
        "👆 Enter your OpenAI API key in the sidebar to begin. "
        "Your key is processed locally and never stored on any server."
    )
    st.stop()

# --- Initialize Engine ---
if st.session_state.engine is None:
    st.session_state.engine = SocraticEngine(api_key=api_key, model=model)

# --- Problem Selection ---
if st.session_state.current_problem is None:
    st.markdown("### Choose a problem to work on")

    problems_for_topic = PROBLEMS[topic]
    for i, problem in enumerate(problems_for_topic):
        with st.container(border=True):
            st.markdown(f"**{problem['title']}**")
            st.caption(problem['description'])
            st.caption(f"Difficulty: {'⭐' * problem['difficulty']}")
            if st.button("Start", key=f"prob_{i}", use_container_width=True):
                st.session_state.current_problem = problem
                # Reset engine for new problem
                st.session_state.engine = SocraticEngine(api_key=api_key, model=model)
                st.session_state.engine.set_problem(problem)
                st.session_state.messages = []
                st.session_state.session_log = []
                st.rerun()

    st.stop()

# --- Display Current Problem ---
problem = st.session_state.current_problem
with st.container(border=True, background_color="#1a1a2e"):
    st.markdown(f"### 📝 {problem['title']}")
    st.markdown(problem['problem_text'])
    if problem.get('hints'):
        with st.expander("💡 Need a hint? (try solving first!)"):
            for hint in problem['hints']:
                st.markdown(f"- {hint}")

st.divider()

# --- Chat Interface ---
# Display history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Initial greeting from tutor
if not st.session_state.messages:
    greeting = st.session_state.engine.start_session()
    st.session_state.messages.append({"role": "assistant", "content": greeting})
    with st.chat_message("assistant"):
        st.markdown(greeting)

# --- Chat Input ---
if prompt := st.chat_input("Your response..."):
    # Display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get tutor response
    with st.chat_message("assistant"):
        with st.spinner("Thinking about your response..."):
            response = st.session_state.engine.respond(prompt)
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})

    # Log the exchange
    stats = st.session_state.engine.get_stats()
    st.session_state.session_log.append({
        "student": prompt,
        "tutor": response,
        "confusion": stats["confusion_level"],
        "independence": stats["independence_score"],
    })

# --- Footer ---
st.divider()
st.caption(
    "Built for Rebuild the Classroom | LV8 Tech Hackathon | "
    "This prototype teaches algebra through Socratic questioning. "
    "The AI never gives answers — it asks questions that guide you to understanding."
)
