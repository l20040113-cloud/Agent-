from agents.base_agent import BaseAgent

class SecurityAgent(BaseAgent):
    def __init__(self, prompt):
        super().__init__("SecurityAgent", prompt)
