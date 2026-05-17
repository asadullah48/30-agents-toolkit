import base64
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = "You are a vision-language agent. Analyze images and answer questions about them."


class VisionLanguageAgent(BaseAgent):
    name = "VisionLanguageAgent"
    description = "Analyzes images using base64 encoding and Claude vision"

    def run(self, inp: AgentInput) -> AgentOutput:
        image_data = inp.context.get("image_base64")
        image_path = inp.context.get("image_path")
        if image_path and not image_data:
            with open(image_path, "rb") as f:
                image_data = base64.b64encode(f.read()).decode()
        if image_data and self.llm.provider == "anthropic":
            messages = [{
                "role": "user",
                "content": [
                    {"type": "image", "source": {"type": "base64", "media_type": "image/jpeg", "data": image_data}},
                    {"type": "text", "text": inp.task},
                ],
            }]
        else:
            image_desc = inp.context.get("image_description", "[image not provided]")
            messages = [{"role": "user", "content": f"Image description: {image_desc}\n\nQuestion: {inp.task}"}]
        response = self.llm.complete(messages=messages, system=SYSTEM_PROMPT)
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"has_image": bool(image_data)},
        )
