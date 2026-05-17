from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
from agents.ch07_orchestration.chain_orchestrator import ChainOrchestrator
from core.llm_client import LLMClient
from core.types import AgentInput


def test_chain_orchestrator_runs_empty_chain():
    orchestrator = ChainOrchestrator(llm=LLMClient(provider="mock"))
    result = orchestrator.run(AgentInput(task="Start"))
    assert result.agent_name == "ChainOrchestrator"
    assert result.metadata["steps"] == 0


def test_chain_orchestrator_passes_output_to_next():
    llm = LLMClient(provider="mock", mock_response="processed output")
    agent1 = AutonomousDecisionAgent(llm=llm)
    agent2 = AutonomousDecisionAgent(llm=llm)
    orchestrator = ChainOrchestrator(llm=llm, agents=[agent1, agent2])
    result = orchestrator.run(AgentInput(task="Original task"))
    assert result.metadata["steps"] == 2
    assert result.result == "processed output"
