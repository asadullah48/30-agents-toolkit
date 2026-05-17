import json
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a data analysis agent. Examine the provided data and return:
- Summary statistics
- Key patterns and trends
- Anomalies or outliers
- Actionable insights"""


class DataAnalysisAgent(BaseAgent):
    name = "DataAnalysisAgent"
    description = "Analyzes CSV/JSON data and returns statistics and insights"

    def run(self, inp: AgentInput) -> AgentOutput:
        data = inp.context.get("data", inp.task)
        data_str = json.dumps(data) if isinstance(data, (dict, list)) else str(data)
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Analyze this data:\n{data_str}\n\nTask: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"data_type": type(data).__name__},
        )
