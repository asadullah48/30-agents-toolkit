import json
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a physical sensing agent. Analyze sensor data and:
- Detect anomalies or out-of-range values
- Identify trends
- Recommend actions if needed"""


class PhysicalSensingAgent(BaseAgent):
    name = "PhysicalSensingAgent"
    description = "Analyzes IoT/sensor data for anomaly detection and trend analysis"

    def run(self, inp: AgentInput) -> AgentOutput:
        sensor_data = inp.context.get("sensor_data", {})
        data_str = json.dumps(sensor_data, indent=2) if sensor_data else inp.task
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Sensor data:\n{data_str}\n\nTask: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"sensor_count": len(sensor_data) if isinstance(sensor_data, dict) else 0},
        )
