from core.llm_client import call_llm

class ArbiterAgent:
    def run(self, agent_outputs):
        prompt = f'''
你是代码审查仲裁专家，请解决以下冲突：

{agent_outputs}

输出统一结论，并说明取舍理由。
'''
        return call_llm(prompt)
