import re
from core.base_agent import BaseAgent
from core.types import AgentInput, AgentOutput

SYSTEM_PROMPT = """You are a code generation agent. Write clean, well-structured code.
Always wrap code in triple backticks with the language tag, e.g. ```python ... ``` """


class CodeGenerationAgent(BaseAgent):
    name = "CodeGenerationAgent"
    description = "Generates code from natural language descriptions"

    def run(self, inp: AgentInput) -> AgentOutput:
        language = inp.context.get("language", "python")
        response = self.llm.complete(
            messages=[{"role": "user", "content": f"Write {language} code for: {inp.task}"}],
            system=SYSTEM_PROMPT,
        )
        code_match = re.search(r"```(?:\w+)?\n(.*?)```", response, re.DOTALL)
        code = code_match.group(1).strip() if code_match else response
        return AgentOutput(
            result=response,
            agent_name=self.name,
            metadata={"language": language, "code": code},
        )
