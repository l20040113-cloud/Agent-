from agents.base_agent import BaseAgent

class StyleAgent(BaseAgent):
    def __init__(self, prompt):
        super().__init__("StyleAgent", prompt)
