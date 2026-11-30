import streamlit as st
from src.agents.supervisor import Supervisor
from src.core.memory import ProjectMemory
from src.core.sandbox import Sandbox

# Page Configuration
st.set_page_config(page_title="Vibe-Teacher | Cockpit", layout="wide")

# Initialize System Components
if 'supervisor' not in st.session_state:
    st.session_state.supervisor = Supervisor()
    st.session_state.memory = ProjectMemory()
    st.session_state.sandbox = Sandbox()

# --- THE COCKPIT UI ---
st.title("🚀 Vibe-Teacher: Cognitive Architect")

# Three-Pane Layout
col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    st.header("📋 Navigator")
    st.info("Current Mission: Build Super Suit Foundation")
    tasks = ["Initialize Workspace", "Build Supervisor", "Setup Vector Memory", "Build Sandbox", "Launch UI"]
    for i, task in enumerate(tasks):
        st.checkbox(task, value=True if i < 4 else False, key=f"task_{i}")

with col2:
    st.header("💻 Canvas")
    user_input = st.text_area("What is our next architectural move?",
                              placeholder="e.g., 'Debug the memory module' or 'Plan the next feature'")

    if st.button("Execute Intent"):
        # 1. Routing
        intent = st.session_state.supervisor.route_intent(user_input)
        st.write(f"**Supervisor routing to:** `{intent}`")

        # 2. Memory Retrieval
        context = st.session_state.memory.query(user_input)
        st.success("Context Retrieved from Vector Memory.")

        # 3. Action
        st.code("# AI Suggestion will appear here based on rationale...", language="python")

with col3:
    st.header("🧠 Intelligence")
    with st.expander("Rationale Log", expanded=True):
        st.write("Current focus: Integrating UI with local core modules.")

    with st.expander("Glossary"):
        st.write("**RAG:** Retrieval-Augmented Generation.")
        st.write("**Sandbox:** Isolated execution environment.")

st.sidebar.markdown("---")
st.sidebar.write("### Architect Status: 10/10")
st.sidebar.write("System: Symbiotic Mode Active")