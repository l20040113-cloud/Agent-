from agents.security_agent import SecurityAgent
from agents.performance_agent import PerformanceAgent
from agents.style_agent import StyleAgent
from agents.reasoning_agent import ReasoningAgent
from agents.dispatcher import Dispatcher
from agents.arbiter_agent import ArbiterAgent
from agents.summary_agent import SummaryAgent

def main(diff_text):
    agents = [
        SecurityAgent("检查安全问题"),
        PerformanceAgent("检查性能问题"),
        StyleAgent("检查代码规范"),
        ReasoningAgent("分析调用链")
    ]

    dispatcher = Dispatcher(agents)
    arbiter = ArbiterAgent()
    summary = SummaryAgent()

    results = dispatcher.run(diff_text)
    resolved = arbiter.run(results)
    report = summary.run(resolved)

    print(report)
    return report


if __name__ == "__main__":
    with open("example.diff", "r", encoding="utf-8") as f:
        diff = f.read()

    main(diff)
