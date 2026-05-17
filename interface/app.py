"""Streamlit UI for the 30 Agents Toolkit."""
from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
from interface.agent_registry import CHAPTERS, ALL_AGENTS, get_agent_meta

st.set_page_config(
    page_title="30 Agents Toolkit",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.agent-card {
    border: 1px solid #e0e0e0; border-radius: 8px;
    padding: 12px 16px; margin: 6px 0; background: #fafafa;
}
.pattern-badge {
    display: inline-block; background: #e8f0fe; color: #1a56db;
    border-radius: 4px; padding: 2px 8px; font-size: 0.75em;
    font-weight: 600; margin-bottom: 6px;
}
.result-box {
    background: #f8fff8; border-left: 4px solid #22c55e;
    padding: 12px; border-radius: 0 6px 6px 0;
    white-space: pre-wrap; font-family: monospace; font-size: 0.85em;
}
.error-box {
    background: #fff8f8; border-left: 4px solid #ef4444;
    padding: 12px; border-radius: 0 6px 6px 0;
    font-family: monospace; font-size: 0.85em;
}
.stat-number { font-size: 2em; font-weight: 700; color: #1a56db; }
</style>
""", unsafe_allow_html=True)


def _init_state() -> None:
    defaults = {
        "selected_agent": None,
        "history": [],
        "stateful_agents": {},
        "provider": "mock",
        "api_key": (st.secrets.get("ANTHROPIC_API_KEY", "") if hasattr(st, "secrets") else "") or os.environ.get("ANTHROPIC_API_KEY", ""),
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

_init_state()


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🤖 30 Agents Toolkit")
    st.caption("31 production-ready AI agent architectures")
    st.divider()

    st.markdown("**LLM Provider**")
    provider = st.radio(
        "provider",
        ["mock", "anthropic"],
        index=0 if st.session_state.provider == "mock" else 1,
        format_func=lambda x: "Mock (no API key)" if x == "mock" else "Anthropic Claude",
        label_visibility="collapsed",
    )
    st.session_state.provider = provider

    if provider == "anthropic":
        api_key = st.text_input(
            "Anthropic API Key", type="password",
            value=st.session_state.api_key, placeholder="sk-ant-...",
        )
        st.session_state.api_key = api_key
        if not api_key:
            st.warning("Enter your API key to use Anthropic.")

    st.divider()
    search = st.text_input("Search agents", placeholder="e.g. planning, RAG, ethics...")

    for chapter in CHAPTERS:
        filtered = [
            a for a in chapter["agents"]
            if not search
            or search.lower() in a.name.lower()
            or search.lower() in a.pattern.lower()
            or search.lower() in a.description.lower()
        ]
        if not filtered:
            continue
        with st.expander(chapter["title"], expanded=not bool(search) or bool(filtered)):
            for agent in filtered:
                selected = st.session_state.selected_agent == agent.id
                label = (">> " if selected else "") + agent.name
                if st.button(label, key=f"btn_{agent.id}", use_container_width=True):
                    st.session_state.selected_agent = agent.id
                    st.rerun()

    st.divider()
    if st.button("Clear Session History", use_container_width=True):
        st.session_state.history = []
        st.session_state.stateful_agents = {}
        st.rerun()


# ── Helpers ───────────────────────────────────────────────────────────────────
def _build_llm():
    from core.llm_client import LLMClient
    if st.session_state.provider == "anthropic" and st.session_state.api_key:
        os.environ["ANTHROPIC_API_KEY"] = st.session_state.api_key
    return LLMClient(provider=st.session_state.provider)


def _build_agent(meta, llm):
    agent_id = meta.id
    if meta.is_stateful and agent_id in st.session_state.stateful_agents:
        return st.session_state.stateful_agents[agent_id]

    if meta.special_setup == "workflow":
        from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
        from agents.ch05_foundations.planning_agent import PlanningAgent
        agent = meta.agent_class(llm=llm)
        agent.add_node("decide", AutonomousDecisionAgent(llm=llm))
        agent.add_node("plan", PlanningAgent(llm=llm))
        agent.add_edge("decide", "plan")
        agent.set_start("decide")
    elif meta.special_setup == "chain":
        from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
        from agents.ch08_reasoning.general_problem_solver import GeneralProblemSolver
        agent = meta.agent_class(llm=llm, agents=[
            AutonomousDecisionAgent(llm=llm),
            GeneralProblemSolver(llm=llm),
        ])
    else:
        agent = meta.agent_class(llm=llm)

    if meta.is_stateful:
        st.session_state.stateful_agents[agent_id] = agent
    return agent


def _run_agent(meta, task: str, context: dict):
    from core.types import AgentInput
    llm = _build_llm()
    agent = _build_agent(meta, llm)
    inp = AgentInput(task=task, context=context if context else None)
    return agent.run(inp)


# ── Welcome screen ────────────────────────────────────────────────────────────
def show_welcome():
    st.markdown("# 🤖 30 Agents Toolkit")
    st.markdown("**31 production-ready AI agent architectures** -- select an agent from the sidebar to begin.")

    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown('<div class="stat-number">31</div>Agents', unsafe_allow_html=True)
    with c2: st.markdown('<div class="stat-number">12</div>Chapters', unsafe_allow_html=True)
    with c3: st.markdown('<div class="stat-number">70</div>Tests', unsafe_allow_html=True)
    with c4: st.markdown('<div class="stat-number">5</div>Patterns', unsafe_allow_html=True)

    st.divider()
    st.markdown("### Agent Catalogue")

    for chapter in CHAPTERS:
        st.markdown(f"**{chapter['title']}**")
        cols = st.columns(3)
        for i, agent in enumerate(chapter["agents"]):
            with cols[i % 3]:
                st.markdown(
                    f'<div class="agent-card">'
                    f'<div class="pattern-badge">{agent.pattern}</div><br>'
                    f'<strong>{agent.name}</strong><br>'
                    f'<small style="color:#666">{agent.description[:90]}...</small>'
                    f'</div>',
                    unsafe_allow_html=True,
                )
                if st.button("Select", key=f"sel_{agent.id}"):
                    st.session_state.selected_agent = agent.id
                    st.rerun()
        st.markdown("")


# ── Agent runner screen ───────────────────────────────────────────────────────
def show_agent_runner(agent_id: str):
    meta = get_agent_meta(agent_id)

    col_title, col_badge = st.columns([3, 1])
    with col_title:
        st.markdown(f"## {meta.name}")
        st.markdown(
            f'<span class="pattern-badge">{meta.pattern}</span>'
            f'&nbsp; <code style="font-size:0.75em;color:#888">{meta.module}</code>',
            unsafe_allow_html=True,
        )
    with col_badge:
        chapter_color = next((c["color"] for c in CHAPTERS if c["key"] == meta.chapter_key), "#888")
        st.markdown(
            f'<div style="background:{chapter_color}22;border:1px solid {chapter_color};'
            f'border-radius:6px;padding:8px 12px;text-align:center;color:{chapter_color};'
            f'font-weight:600;font-size:0.85em;">Ch {meta.chapter_num}<br>{meta.chapter_title}</div>',
            unsafe_allow_html=True,
        )

    st.markdown(f"> {meta.description}")

    if meta.is_stateful:
        st.info(
            "This agent maintains state across runs in this session. "
            "Use 'Clear Session History' in the sidebar to reset.",
            icon="💾",
        )

    st.divider()

    with st.form("agent_form", clear_on_submit=False):
        task = st.text_area("Task", value=meta.example_task, height=110,
                             help="Describe what you want the agent to do.")

        context: dict = {}
        if meta.context_fields:
            st.markdown("**Additional Context**")
            for field_name in meta.context_fields:
                label = field_name.replace("_", " ").title()
                context[field_name] = st.text_input(label, placeholder=f"Enter {label.lower()}...")

        submitted = st.form_submit_button("Run Agent", type="primary", use_container_width=True)

    if submitted:
        if not task.strip():
            st.warning("Please enter a task.")
            return
        if st.session_state.provider == "anthropic" and not st.session_state.api_key:
            st.error("Anthropic API key required. Switch to Mock mode or enter your key.")
            return

        with st.spinner(f"Running {meta.name}..."):
            try:
                result = _run_agent(meta, task, {k: v for k, v in context.items() if v})
            except Exception as exc:
                st.error(f"Unexpected error: {exc}")
                return

        st.divider()
        if result.success:
            st.success(f"Completed  |  Agent: {result.agent_name}")
            st.markdown(f'<div class="result-box">{result.result}</div>', unsafe_allow_html=True)
        else:
            st.error(f"Agent returned failure  |  {result.error or 'Unknown error'}")
            if result.result:
                st.markdown(f'<div class="error-box">{result.result}</div>', unsafe_allow_html=True)

        if result.metadata:
            with st.expander("Metadata / Structured Output"):
                st.json(result.metadata)

        st.session_state.history.insert(0, {
            "agent": meta.name,
            "task_preview": task[:60] + ("..." if len(task) > 60 else ""),
            "success": result.success,
            "result": result.result,
        })

    if st.session_state.history:
        st.divider()
        with st.expander(f"Run History ({len(st.session_state.history)} runs)"):
            for i, run in enumerate(st.session_state.history):
                icon = "OK" if run["success"] else "FAIL"
                st.markdown(f"**{icon}** `{run['agent']}` -- {run['task_preview']}")
                if i < len(st.session_state.history) - 1:
                    st.markdown("---")


# ── Router ────────────────────────────────────────────────────────────────────
if st.session_state.selected_agent:
    show_agent_runner(st.session_state.selected_agent)
else:
    show_welcome()


def cli() -> None:
    """Launch the Streamlit app. Used by the agents-toolkit console script."""
    import subprocess
    app_path = Path(__file__)
    subprocess.run(["streamlit", "run", str(app_path), "--server.headless", "false"], check=False)

