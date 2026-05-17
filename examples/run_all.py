"""Run all 31 agents with a single task and print a results table."""
from rich.console import Console
from rich.table import Table

from core.llm_client import LLMClient
from core.types import AgentInput


def run_all_agents() -> None:
    from agents.ch05_foundations.autonomous_decision import AutonomousDecisionAgent
    from agents.ch05_foundations.memory_augmented import MemoryAugmentedAgent
    from agents.ch05_foundations.planning_agent import PlanningAgent
    from agents.ch06_knowledge.document_intelligence import DocumentIntelligenceAgent
    from agents.ch06_knowledge.knowledge_retrieval import KnowledgeRetrievalAgent
    from agents.ch06_knowledge.scientific_research import ScientificResearchAgent
    from agents.ch07_orchestration.agentic_workflow import AgenticWorkflowSystem
    from agents.ch07_orchestration.chain_orchestrator import ChainOrchestrator
    from agents.ch07_orchestration.tool_using import ToolUsingAgent
    from agents.ch08_reasoning.data_analysis import DataAnalysisAgent
    from agents.ch08_reasoning.general_problem_solver import GeneralProblemSolver
    from agents.ch08_reasoning.verification_agent import VerificationAgent
    from agents.ch09_software_dev.code_generation import CodeGenerationAgent
    from agents.ch09_software_dev.security_hardened import SecurityHardenedAgent
    from agents.ch09_software_dev.self_improving import SelfImprovingAgent
    from agents.ch10_conversational.content_creation import ContentCreationAgent
    from agents.ch10_conversational.conversational_agent import ConversationalAgent
    from agents.ch10_conversational.recommendation_agent import RecommendationAgent
    from agents.ch11_multimodal.audio_processing import AudioProcessingAgent
    from agents.ch11_multimodal.physical_sensing import PhysicalSensingAgent
    from agents.ch11_multimodal.vision_language import VisionLanguageAgent
    from agents.ch12_ethical.ethical_reasoning import EthicalReasoningAgent
    from agents.ch12_ethical.explainable_agent import ExplainableAgent
    from agents.ch13_healthcare.healthcare_intelligence import HealthcareIntelligenceAgent
    from agents.ch13_healthcare.scientific_discovery import ScientificDiscoveryAgent
    from agents.ch14_financial.financial_advisory import FinancialAdvisoryAgent
    from agents.ch14_financial.legal_intelligence import LegalIntelligenceAgent
    from agents.ch15_education.collective_intelligence import CollectiveIntelligenceAgent
    from agents.ch15_education.education_intelligence import EducationIntelligenceAgent
    from agents.ch16_embodied.domain_transforming import DomainTransformingAgent
    from agents.ch16_embodied.embodied_intelligence import EmbodiedIntelligenceAgent

    llm = LLMClient()

    # AgenticWorkflowSystem requires at least one node configured
    workflow = AgenticWorkflowSystem(llm=llm)
    workflow.add_node("decision", AutonomousDecisionAgent(llm=llm))
    workflow.set_start("decision")

    agents_list = [
        AutonomousDecisionAgent(llm=llm),
        PlanningAgent(llm=llm),
        MemoryAugmentedAgent(llm=llm),
        KnowledgeRetrievalAgent(llm=llm),
        DocumentIntelligenceAgent(llm=llm),
        ScientificResearchAgent(llm=llm),
        ToolUsingAgent(llm=llm),
        ChainOrchestrator(llm=llm),
        workflow,
        DataAnalysisAgent(llm=llm),
        VerificationAgent(llm=llm),
        GeneralProblemSolver(llm=llm),
        CodeGenerationAgent(llm=llm),
        SecurityHardenedAgent(llm=llm),
        SelfImprovingAgent(llm=llm),
        ConversationalAgent(llm=llm),
        ContentCreationAgent(llm=llm),
        RecommendationAgent(llm=llm),
        VisionLanguageAgent(llm=llm),
        AudioProcessingAgent(llm=llm),
        PhysicalSensingAgent(llm=llm),
        EthicalReasoningAgent(llm=llm),
        ExplainableAgent(llm=llm),
        HealthcareIntelligenceAgent(llm=llm),
        ScientificDiscoveryAgent(llm=llm),
        FinancialAdvisoryAgent(llm=llm),
        LegalIntelligenceAgent(llm=llm),
        EducationIntelligenceAgent(llm=llm),
        CollectiveIntelligenceAgent(llm=llm),
        EmbodiedIntelligenceAgent(llm=llm),
        DomainTransformingAgent(llm=llm),
    ]

    console = Console()
    table = Table(title="30 Agents Toolkit — All 31 Agents End-to-End")
    table.add_column("#", style="dim", width=3)
    table.add_column("Agent", style="cyan", no_wrap=True)
    table.add_column("Status", width=6)
    table.add_column("Result Preview")

    for i, agent in enumerate(agents_list, 1):
        try:
            result = agent.run(AgentInput(task="Demonstrate your capability in one sentence."))
            status = "[green]PASS[/green]" if result.success else "[red]FAIL[/red]"
            preview = result.result[:70].replace("\n", " ") + "..."
        except Exception as e:
            status = "[red]ERR[/red]"
            preview = str(e)[:70]
        table.add_row(str(i), agent.name, status, preview)

    console.print(table)
    console.print(f"\n[bold green]Total agents: {len(agents_list)}[/bold green]")


if __name__ == "__main__":
    run_all_agents()
