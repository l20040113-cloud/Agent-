def call_llm(prompt: str):
    """
    本地 mock LLM（无API版本）
    根据 prompt 关键词返回模拟审查结果
    """

    if "security" in prompt.lower():
        return """[安全审查]
- 检测到潜在 SQL 注入风险：未使用参数化查询
- 用户输入未做校验，建议增加输入过滤
- 建议使用 ORM 或 prepared statements
"""

    elif "performance" in prompt.lower():
        return """[性能分析]
- 存在重复数据库查询（N+1问题）
- 建议增加缓存（Redis）
- 循环内存在IO操作，建议批处理优化
"""

    elif "style" in prompt.lower() or "lint" in prompt.lower():
        return """[代码规范]
- 变量命名不符合 snake_case 规范
- 存在未使用的 import
- 函数过长（>50行），建议拆分
"""

    elif "logic" in prompt.lower():
        return """[逻辑分析]
- 检测到潜在空指针异常
- 分支条件未覆盖所有情况
- 并发情况下可能存在竞态条件
"""

    else:
        return """[综合审查]
- 建议增加单元测试覆盖
- 注意异常处理完整性
"""