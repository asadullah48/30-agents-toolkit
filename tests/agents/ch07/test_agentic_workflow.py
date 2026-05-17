from agents.ch07_orchestration.agentic_workflow import AgenticWorkflowSystem
from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
from core.llm_client import LLMClient
from core.types import AgentInput


def test_workflow_no_start_node():
    wf = AgenticWorkflowSystem(llm=LLMClient(provider="mock"))
    result = wf.run(AgentInput(task="test"))
    assert result.success is False


def test_workflow_single_node():
    llm = LLMClient(provider="mock", mock_response="done")
    wf = AgenticWorkflowSystem(llm=llm)
    wf.add_node("step1", AutonomousDecisionAgent(llm=llm))
    wf.set_start("step1")
    result = wf.run(AgentInput(task="run workflow"))
    assert result.success is True
    assert "step1" in result.metadata["path"]
