from agents.base_agent import BaseAgent

class ReasoningAgent(BaseAgent):
    def __init__(self, prompt):
        super().__init__("ReasoningAgent", prompt)
