from core.llm_client import call_llm

class BaseAgent:
    def __init__(self, name, prompt_template):
        self.name = name
        self.prompt_template = prompt_template

    def run(self, context):
        prompt = self.prompt_template.format(context=context)
        return call_llm(prompt)
