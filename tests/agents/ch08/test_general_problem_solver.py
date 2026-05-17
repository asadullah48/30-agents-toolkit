from agents.ch08_reasoning.general_problem_solver import GeneralProblemSolver
from core.llm_client import LLMClient
from core.types import AgentInput


def test_solver_returns_result():
    agent = GeneralProblemSolver(llm=LLMClient(provider="mock", mock_response="THINK: analyze | ACT: check | OBSERVE: done | SOLUTION: 42"))
    result = agent.run(AgentInput(task="What is 6 times 7?"))
    assert result.success is True
    assert result.agent_name == "GeneralProblemSolver"
    assert result.metadata["iterations"] >= 1


def test_solver_respects_max_iterations():
    agent = GeneralProblemSolver(llm=LLMClient(provider="mock", mock_response="THINK: still thinking"), max_iterations=3)
    result = agent.run(AgentInput(task="Hard problem"))
    assert result.metadata["iterations"] <= 3
