from core.llm_client import call_llm

class SummaryAgent:
    def run(self, all_results):
        prompt = f'''
请生成最终代码审查报告：

{all_results}

要求：
1. 分级（高/中/低）
2. 可执行建议
3. Markdown 输出
'''
        return call_llm(prompt)
