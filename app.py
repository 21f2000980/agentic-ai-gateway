import time
import streamlit as st
from main import run_guardrail_agent

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="Agentic AI Gateway",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------------------------
# STYLING
# --------------------------------------------------

st.markdown("""
<style>

.main-header {
    background: linear-gradient(90deg,#111827,#2563eb);
    padding:20px;
    border-radius:12px;
    color:white;
    text-align:center;
    margin-bottom:20px;
}

.app-card {
    background:#f8fafc;
    border:1px solid #e5e7eb;
    border-radius:8px;
    padding:10px;
    margin-bottom:8px;
}

.small-text {
    color:#64748b;
    font-size:12px;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="main-header">
    <h1>🤖 Agentic AI Gateway</h1>
    <p>LangGraph • Guardrails • Intent Routing • Multi-Agent Ready</p>
</div>
""", unsafe_allow_html=True)

# --------------------------------------------------
# DEFAULT APPLICATIONS
# --------------------------------------------------

DEFAULT_APPLICATIONS = [
    {
        "name": "rag_agent",
        "description":
        "Milvus + PostgreSQL powered document retrieval and question answering"
    },
    {
        "name": "research_agent",
        "description":
        "Multi-source research and information synthesis"
    },
    {
        "name": "sql_agent",
        "description":
        "Natural language database querying and analytics"
    },
    {
        "name": "summarizer_agent",
        "description":
        "Long-form content summarization"
    },
    {
        "name": "translator_agent",
        "description":
        "Multi-language translation workflows"
    },
    {
        "name": "workflow_agent",
        "description":
        "Multi-step task execution and orchestration"
    }
]

st.session_state.setdefault(
    "applications",
    DEFAULT_APPLICATIONS
)

st.session_state.setdefault(
    "model",
    "gemini-2.5-flash"
)

# --------------------------------------------------
# MODELS
# --------------------------------------------------

MODEL_OPTIONS = {
    "gemini-2.5-flash": "Gemini 2.5 Flash",
    "gemini-2.5-pro": "Gemini 2.5 Pro"
}

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.header("⚙️ Configuration")

    st.subheader("🤖 Model")

    st.session_state.model = st.selectbox(
        "Select Model",
        options=list(MODEL_OPTIONS.keys()),
        format_func=lambda x: MODEL_OPTIONS[x],
        index=list(MODEL_OPTIONS.keys()).index(
            st.session_state.model
        )
    )

    st.markdown("---")

    st.subheader("🚀 Registered Agents")

    with st.form(
        "add_application",
        clear_on_submit=True
    ):

        app_name = st.text_input(
            "Agent Name"
        )

        app_desc = st.text_input(
            "Description"
        )

        submitted = st.form_submit_button(
            "Add Agent"
        )

        if submitted and app_name.strip():

            if any(
                a["name"].lower() == app_name.lower()
                for a in st.session_state.applications
            ):

                st.error(
                    "Agent already exists"
                )

            else:

                st.session_state.applications.append(
                    {
                        "name":
                        app_name.strip().lower(),

                        "description":
                        app_desc.strip()
                        if app_desc.strip()
                        else "No description provided"
                    }
                )

                st.success(
                    f"Added {app_name}"
                )

                st.rerun()

    st.markdown("---")

    for idx, app in enumerate(
        st.session_state.applications
    ):

        col1, col2 = st.columns([4,1])

        with col1:

            st.markdown(
                f"""
                <div class="app-card">
                    <strong>{app['name']}</strong><br>
                    <span class="small-text">
                    {app['description']}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            if st.button(
                "🗑️",
                key=f"delete_{idx}"
            ):

                st.session_state.applications.pop(
                    idx
                )

                st.rerun()

# --------------------------------------------------
# LAYOUT
# --------------------------------------------------

left_col, right_col = st.columns(
    [3,1]
)

# --------------------------------------------------
# MAIN
# --------------------------------------------------

with left_col:

    st.header(
        "🔍 Request Analysis"
    )
    
    st.subheader(
    "🏗️ LangGraph Workflow"
)

    st.code(
    """
    START
    ↓
    Guardrail Node
    ↓
    Router Node
    ↓
    Agent Registry
    ↓
    Selected Agent
    ↓
    END
    """
    )

    st.subheader(
        "🔌 Agent Registry"
    )

    st.code(
    """
    rag_agent          (Future)
    research_agent     (Future)
    sql_agent          (Future)
    summarizer_agent   (Future)
    translator_agent   (Future)
    workflow_agent     (Future)
    """
    )



    user_input = st.text_area(
        "Enter your request",
        height=150,
        placeholder="""
Examples:

• Answer questions from enterprise documents
• Summarize uploaded PDFs
• Query PostgreSQL database
• Research supplier onboarding requirements
• Translate multilingual content
• Execute multi-step workflows
"""
    )

    if st.button(
        "Analyze Request",
        type="primary"
    ):

        if not user_input.strip():

            st.warning(
                "Please enter a request."
            )

        else:

            with st.spinner(
                "Running Gateway..."
            ):

                start_time = time.time()

                application_names = [
                    app["name"]
                    for app
                    in st.session_state.applications
                ]

                result = run_guardrail_agent(
                    user_input=user_input,
                    available_domains=application_names,
                    model_name=st.session_state.model
                )

                elapsed = (
                    time.time()
                    - start_time
                )

                st.markdown("---")

                if result["status"] == "BLOCKED":

                    st.error(
                        f"🚫 BLOCKED ({elapsed:.2f}s)"
                    )

                    st.write(
                        result["reason"]
                    )

                elif (
                    result["status"]
                    == "OUT_OF_SCOPE"
                ):

                    st.warning(
                        f"⚠️ OUT OF SCOPE ({elapsed:.2f}s)"
                    )

                else:

                    st.success(
                        f"✅ Routed To: {result['domain']} ({elapsed:.2f}s)"
                    )

                    col_a, col_b = st.columns(2)

                    with col_a:

                        st.metric(
                            "Intent",
                            result["intent"]
                        )

                    with col_b:

                        st.metric(
                            "Confidence",
                            f"{result['confidence']:.0%}"
                        )

                        st.info(
        f"Reason: {result['reason']}"
    )

                        if result.get(
                            "agent_response"
                        ):

                            st.subheader(
                                "🤖 Agent Execution"
                            )

                            st.json(
                                result["agent_response"]
                            )

                        st.subheader(
                            "Execution Trace"
                        )

                        st.code(
                        f"""
                        START
                        ↓
                        Guardrail Node
                        ↓
                        Router Node
                        ↓
                        Agent Registry
                        ↓
                        {result['domain']}
                        ↓
                        END
                        """
                        )

                    st.code(
f"""
START
  ↓
Guardrail Node
  ↓
Router Node
  ↓
{result['domain']}
  ↓
END
"""
                    )

# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

with right_col:

    st.header(
        "📊 Platform Status"
    )

    st.metric(
        "Agents",
        len(
            st.session_state.applications
        )
    )

    st.metric(
        "Model",
        MODEL_OPTIONS[
            st.session_state.model
        ]
    )

    st.metric(
        "Gateway",
        "Active"
    )
    
    st.metric(
    "Registry",
    "Ready"
)

    st.markdown("---")

    st.subheader(
        "Enterprise Features"
    )

    st.checkbox(
        "LangGraph Workflow",
        value=True,
        disabled=True
    )

    st.checkbox(
        "Prompt Injection Detection",
        value=True,
        disabled=True
    )

    st.checkbox(
        "Intent Classification",
        value=True,
        disabled=True
    )

    st.checkbox(
        "Agent Registry",
        value=True,
        disabled=True
    )

    st.checkbox(
        "RAG Integration (Milvus)",
        value=True,
        disabled=True
    )

    st.checkbox(
        "FastAPI Backend",
        value=True,
        disabled=True
    )

    st.checkbox(
        "PostgreSQL",
        value=True,
        disabled=True
    )

    st.checkbox(
        "Docker Ready",
        value=True,
        disabled=True
    )

    st.markdown("---")

    st.subheader(
        "Tech Stack"
    )

    st.write("• Gemini 2.5 Flash")
    st.write("• LangGraph")
    st.write("• Agent Registry")
    st.write("• FastAPI")
    st.write("• Streamlit")
    st.write("• Milvus")
    st.write("• PostgreSQL")
    st.write("• Docker")

# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("---")

st.caption(
    "Agentic AI Gateway | "
    "LangGraph + Gemini + Agent Registry + FastAPI + Milvus + PostgreSQL"
)

