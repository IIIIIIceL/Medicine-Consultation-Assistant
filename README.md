# Medication Consultation Assistant (MCA)

智能用药咨询助手 · Python 项目骨架

## 当前状态

仅完成项目目录与模块接口占位。尚未实现模型调用、知识库检索、Agent 决策、药物相互作用查询、提醒及医疗安全策略。本项目不提供实际医疗建议。

## 计划架构

- app/agent.py：Agent 控制与工具调度
- app/llm.py：大模型服务接口
- app/rag.py：知识库检索接口
- app/tools.py：药品查询和提醒工具接口
- app/safety.py：医疗安全与证据检查接口
- scripts/build_index.py：离线知识库构建入口
- data/：原始数据、处理数据、检索索引
- docs/：需求与设计文档占位
- tests/：基础结构检查

不依赖 LangChain、LangGraph 等 Agent 框架。后续可以直接通过原生 Python 实现工具执行循环和业务逻辑。

## 本地运行

需要 Python 3.10 或更高版本。在仓库根目录执行：

    python -m app.main
    python -m unittest discover -s tests -v

当前运行仅输出骨架状态，不调用任何模型或医疗服务。

## 数据与安全

不要提交 API 密钥、患者信息、未经授权的数据或生成的本地索引。真实业务功能和验收测试将在后续开发中补充。
