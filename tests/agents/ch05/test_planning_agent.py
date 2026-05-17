from agents.ch05_foundations.planning_agent import PlanningAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_planning_agent_returns_result():
    agent = PlanningAgent(llm=LLMClient(provider="mock", mock_response="Step 1: Do this\nStep 2: Do that"))
    result = agent.run(AgentInput(task="Build a web app"))
    assert result.success is True
    assert result.agent_name == "PlanningAgent"


def test_planning_agent_extracts_steps():
    mock_resp = "Step 1: Research\nStep 2: Design\nStep 3: Build"
    agent = PlanningAgent(llm=LLMClient(provider="mock", mock_response=mock_resp))
    result = agent.run(AgentInput(task="Launch a product"))
    assert result.metadata["step_count"] == 3
    assert len(result.metadata["steps"]) == 3
