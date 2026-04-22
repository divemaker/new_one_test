#!/usr/bin/env python3
"""
简历优化Agent使用示例
"""

import asyncio
import json
from src.agents.agent_manager import AgentManager


async def main():
    """主函数"""
    print("=" * 60)
    print("简历优化Agent使用示例")
    print("=" * 60)

    # 示例简历文本
    resume_text = """张三
Python开发工程师

联系方式：
• 邮箱：zhangsan@example.com
• 电话：13800138000

技能：
• Python编程（3年经验）
• FastAPI框架开发
• Docker基础使用
• Git版本控制

工作经历：
2022.01 - 至今 | ABC科技有限公司 | Python开发工程师
• 负责后端API开发，使用FastAPI框架
• 参与智能客服系统开发，集成LLM实现基础问答功能
• 使用Docker部署应用

2020.07 - 2021.12 | XYZ软件公司 | 初级Python开发
• 参与数据分析平台开发
• 使用Pandas进行数据处理
• 编写自动化测试脚本

项目经验：
1. 智能客服系统（2022.03 - 2022.12）
   • 技术栈：Python, FastAPI, OpenAI API, Docker
   • 职责：后端API开发，集成LLM实现智能问答
   • 成果：系统日处理咨询量1000+

2. 数据分析平台（2020.09 - 2021.06）
   • 技术栈：Python, Pandas, Matplotlib, Flask
   • 职责：数据处理模块开发，可视化图表生成
   • 成果：提升数据处理效率30%

教育背景：
2016.09 - 2020.06 | 华东理工大学 | 计算机科学与技术 | 本科"""

    # 示例职位描述（来自target.txt）
    job_description = """# AI Agent 开发工程师

## 岗位职责

- 参与 AI 智能体（Agent）系统的设计与开发，打造能理解、规划并执行任务的智能应用
- 构建基于大语言模型的记忆、工具调用与多智能体协作能力
- 参与设计 AI 驱动的交互流程，提升产品的智能化与易用性
- 探索 Agent 在真实业务场景中的落地，如智能助手、自动化工作流、内容生成等
- 与产品和算法团队协作，快速迭代并上线新功能

## 技术栈

- Python / JavaScript / TypeScript
- OpenAI / Claude / Gemini / DeepSeek 等主流大模型 API
- 向量数据库、工具调用、智能体框架

## 任职要求

### 必备条件

- 本科及以上在读，计算机相关专业优先
- 熟悉至少一门编程语言（Python / JavaScript / TypeScript）
- 对大语言模型（LLM）和 AI Agent 有好奇心，愿意主动学习
- 逻辑清晰，态度认真，能与团队顺畅沟通

### 加分项

- 有前后端项目开发经验
- 了解向量数据库、RAG、智能体框架等技术
- 对 AI 产品有自己的想法"""

    print("\n1. 初始化Agent管理器...")
    manager = AgentManager()
    await manager.initialize(use_llm=False)  # 使用模拟模式，无需API Key
    print("   ✓ Agent管理器初始化完成")

    print("\n2. 检查Agent状态...")
    status = manager.get_agent_status()
    print(f"   - 初始化状态: {status['initialized']}")
    print(f"   - 主协调Agent: {status['orchestrator']}")
    print(f"   - 分析匹配Agent: {status['analyzer']}")
    print(f"   - 优化生成Agent: {status['optimizer']}")
    print(f"   - LLM客户端: {status['llm_client']}")
    print(f"   - LLM已配置: {status['llm_configured']}")

    print("\n3. 分析简历匹配度...")
    print("   正在分析简历与职位描述的匹配度...")
    analysis_result = await manager.analyze_resume(resume_text, job_description)

    if "error" in analysis_result:
        print(f"   ✗ 分析失败: {analysis_result['error']}")
    else:
        print(f"   ✓ 分析完成，匹配度: {analysis_result.get('match_score', 0):.2%}")

        print("\n   匹配亮点:")
        for i, highlight in enumerate(analysis_result.get("highlights", [])[:3], 1):
            print(f"     {i}. {highlight}")

        print("\n   主要缺口:")
        for i, gap in enumerate(analysis_result.get("gaps", [])[:3], 1):
            print(f"     {i}. {gap}")

        print("\n   优化建议:")
        for i, suggestion in enumerate(analysis_result.get("suggestions", [])[:3], 1):
            print(f"     {i}. {suggestion}")

    print("\n4. 优化简历内容...")
    print("   正在生成优化后的简历...")
    optimization_result = await manager.optimize_resume(
        resume_text, job_description, user_confirmation=True
    )

    if "error" in optimization_result:
        print(f"   ✗ 优化失败: {optimization_result['error']}")
    else:
        analysis_data = optimization_result.get("analysis", {})
        optimization_data = optimization_result.get("optimization", {})

        if analysis_data:
            print(f"   ✓ 优化完成，匹配度: {analysis_data.get('match_score', 0):.2%}")

        if optimization_data:
            print(f"   - 原始长度: {optimization_data.get('original_length', 0)} 字符")
            print(f"   - 优化后长度: {optimization_data.get('optimized_length', 0)} 字符")
            print(f"   - 是否应用更改: {optimization_data.get('changes_applied', False)}")

            print("\n   优化说明:")
            for i, note in enumerate(optimization_data.get("optimization_notes", [])[:3], 1):
                print(f"     {i}. {note}")

            # 显示优化后的简历片段
            optimized_resume = optimization_data.get("optimized_resume", "")
            if optimized_resume:
                print("\n   优化后的简历片段（前200字符）:")
                print("   " + "-" * 50)
                preview = optimized_resume[:200] + "..." if len(optimized_resume) > 200 else optimized_resume
                for line in preview.split('\n')[:5]:
                    print(f"   {line}")
                print("   " + "-" * 50)

    print("\n5. 获取使用统计...")
    stats = manager.get_usage_stats()
    print(f"   - LLM请求数: {stats.get('llm_requests', 0)}")
    print(f"   - LLM Token使用量: {stats.get('llm_tokens', 0)}")
    print(f"   - LLM是否启用: {stats.get('llm_enabled', False)}")

    print("\n6. 清理资源...")
    await manager.shutdown()
    print("   ✓ Agent管理器已关闭")

    print("\n" + "=" * 60)
    print("示例运行完成！")
    print("=" * 60)

    print("\n下一步:")
    print("1. 配置DeepSeek API Key以使用真实AI能力")
    print("2. 运行 'python main.py' 启动API服务")
    print("3. 访问 http://localhost:8000/docs 查看API文档")
    print("4. 使用example_usage.py中的函数测试API")


if __name__ == "__main__":
    asyncio.run(main())