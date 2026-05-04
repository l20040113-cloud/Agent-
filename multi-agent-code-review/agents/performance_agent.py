from agents.base_agent import BaseAgent

class PerformanceAgent(BaseAgent):
    def __init__(self, prompt):
        super().__init__("PerformanceAgent", prompt)
