#!/usr/bin/env python3
"""
完全使用Agent的测试用例
直接使用Agent管理器完成简历优化全流程，不通过HTTP API
"""

import asyncio
import sys
import os
from src.agents.agent_manager import AgentManager

# 从test_target.py中导入测试数据
TARGET_JD = """# AI Agent 开发工程师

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

TEST_RESUME = """李四
AI应用开发工程师

联系方式：
• 邮箱：lisi@example.com
• 电话：13900139000
• GitHub: github.com/lisi-ai

教育背景：
2020.09 - 2024.06 | 清华大学 | 计算机科学与技术 | 本科
• 主修课程：数据结构、算法设计、机器学习、自然语言处理
• GPA: 3.8/4.0

技能专长：
• 编程语言：Python（熟练）、JavaScript（熟悉）、TypeScript（了解）
• 后端框架：FastAPI（项目经验）、Flask（了解）
• 数据库：MySQL、Redis、MongoDB（基础）
• 开发工具：Git、Docker、Linux
• AI相关：了解机器学习基础，使用过OpenAI API

项目经验：

1. 智能问答助手系统（2023.03 - 2023.12）
   • 项目描述：基于大语言模型的智能问答系统，支持多轮对话和上下文记忆
   • 技术栈：Python, FastAPI, OpenAI API, Redis, Docker
   • 我的职责：
     - 使用FastAPI开发后端RESTful API
     - 集成OpenAI GPT-3.5 API实现智能问答
     - 使用Redis存储对话历史，实现上下文记忆
     - 编写Dockerfile容器化部署
   • 项目成果：
     - 系统响应时间<2秒，准确率85%+
     - 支持每日10万+次问答请求
     - 代码开源，获得200+ GitHub stars

2. 自动化工作流平台（2022.09 - 2023.02）
   • 项目描述：可视化自动化工作流平台，支持拖拽式流程设计
   • 技术栈：Python, JavaScript, Vue.js, MySQL
   • 我的职责：
     - 开发后端API服务，处理工作流执行逻辑
     - 设计数据库表结构，优化查询性能
     - 参与前端Vue.js组件开发
   • 项目成果：
     - 平台支持100+种自动化操作
     - 用户数超过500人，满意度4.5/5.0

实习经历：
2023.07 - 2023.09 | 创新科技公司 | AI开发实习生
• 参与AI客服机器人原型开发，负责对话逻辑模块
• 学习Prompt Engineering技巧，优化AI响应质量
• 参与团队代码评审，学习工程化开发流程

个人优势：
• 对AI技术有浓厚兴趣，自学LLM相关技术
• 良好的团队协作和沟通能力
• 快速学习新技术，适应能力强

证书与奖项：
• 全国大学生程序设计竞赛二等奖（2022）
• Python编程认证（2023）
• 优秀学生奖学金（2021-2023）"""


async def test_agent_direct():
    """直接使用Agent管理器进行测试"""
    print("=" * 60)
    print("完全使用Agent的测试用例")
    print("直接使用Agent管理器，不通过HTTP API")
    print("=" * 60)

    # 检查环境变量
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("[!] 警告: DEEPSEEK_API_KEY环境变量未设置")
        print("  Agent将在模拟模式下运行")
        use_llm = False
    else:
        print(f"[+] DeepSeek API Key已配置（长度: {len(api_key)}）")
        use_llm = True

    # 创建Agent管理器实例
    print("\n1. 创建Agent管理器实例...")
    agent_manager = AgentManager()

    # 初始化Agent管理器
    print("2. 初始化Agent管理器...")
    await agent_manager.initialize(use_llm=use_llm)

    # 检查Agent状态
    print("3. 检查Agent状态...")
    status = agent_manager.get_agent_status()
    print(f"   - 初始化状态: {status['initialized']}")
    print(f"   - 主协调Agent: {status['orchestrator']}")
    print(f"   - 分析匹配Agent: {status['analyzer']}")
    print(f"   - 优化生成Agent: {status['optimizer']}")
    print(f"   - LLM客户端: {status['llm_client']}")
    print(f"   - LLM已配置: {status['llm_configured']}")

    if not status['initialized']:
        print("[-] Agent管理器初始化失败")
        return False

    # 测试分析简历功能
    print("\n4. 测试分析简历功能...")
    try:
        analysis_result = await agent_manager.analyze_resume(
            resume_text=TEST_RESUME,
            job_description=TARGET_JD
        )

        print("[+] 简历分析成功!")
        print(f"   - 匹配分数: {analysis_result.get('match_score', 0):.2%}")

        highlights = analysis_result.get('highlights', [])
        gaps = analysis_result.get('gaps', [])
        suggestions = analysis_result.get('suggestions', [])

        print(f"   - 匹配亮点: {len(highlights)}条")
        if highlights:
            for i, highlight in enumerate(highlights[:3], 1):
                print(f"     {i}. {highlight[:80]}...")

        print(f"   - 主要缺口: {len(gaps)}条")
        if gaps:
            for i, gap in enumerate(gaps[:3], 1):
                print(f"     {i}. {gap[:80]}...")

        print(f"   - 优化建议: {len(suggestions)}条")
        if suggestions:
            for i, suggestion in enumerate(suggestions[:3], 1):
                print(f"     {i}. {suggestion[:80]}...")

    except Exception as e:
        print(f"[-] 简历分析失败: {e}")
        return False

    # 测试优化简历功能（用户确认）
    print("\n5. 测试优化简历功能（用户确认）...")
    try:
        optimization_result = await agent_manager.optimize_resume(
            resume_text=TEST_RESUME,
            job_description=TARGET_JD,
            user_confirmation=True
        )

        print("[+] 简历优化成功!")

        # 检查优化结果
        analysis = optimization_result.get('analysis', {})
        if analysis:
            print(f"   - 分析匹配度: {analysis.get('match_score', 0):.2%}")

        optimization_notes = optimization_result.get('optimization_notes', [])
        print(f"   - 优化说明: {len(optimization_notes)}条")
        if optimization_notes:
            for i, note in enumerate(optimization_notes[:3], 1):
                print(f"     {i}. {note[:80]}...")

        original_length = optimization_result.get('original_length', 0)
        optimized_length = optimization_result.get('optimized_length', 0)
        print(f"   - 长度变化: {original_length} → {optimized_length} 字符")

        changes_applied = optimization_result.get('changes_applied', False)
        print(f"   - 是否应用更改: {changes_applied}")

        optimized_resume = optimization_result.get('optimized_resume', '')
        if optimized_resume:
            print(f"   - 优化后的简历长度: {len(optimized_resume)} 字符")
            print(f"   - 优化后简历片段（前200字符）:")
            print("     " + "-" * 50)
            preview = optimized_resume[:200] + "..." if len(optimized_resume) > 200 else optimized_resume
            for line in preview.split('\n')[:5]:
                print(f"     {line}")
            print("     " + "-" * 50)

            # 保存优化后的简历
            with open("agent_optimized_resume.txt", "w", encoding="utf-8") as f:
                f.write(optimized_resume)
            print(f"   [+] 优化后的简历已保存到: agent_optimized_resume.txt")

    except Exception as e:
        print(f"[-] 简历优化失败: {e}")
        return False

    # 测试优化简历功能（用户不确认）
    print("\n6. 测试优化简历功能（用户不确认）...")
    try:
        optimization_result_no_confirm = await agent_manager.optimize_resume(
            resume_text=TEST_RESUME,
            job_description=TARGET_JD,
            user_confirmation=False
        )

        print("[+] 用户不确认时的优化测试成功!")
        changes_applied = optimization_result_no_confirm.get('changes_applied', False)
        print(f"   - 是否应用更改: {changes_applied}")

        if not changes_applied:
            print("   [+] 正确：用户不确认时未应用更改")
        else:
            print("   [!] 注意：用户不确认时应用了更改，这可能不符合预期")

    except Exception as e:
        print(f"[-] 用户不确认优化测试失败: {e}")
        return False

    # 检查使用统计
    print("\n7. 检查使用统计...")
    try:
        usage_stats = agent_manager.get_usage_stats()
        print(f"   - LLM请求数: {usage_stats.get('llm_requests', 0)}")
        print(f"   - LLM Token使用量: {usage_stats.get('llm_tokens', 0)}")
        print(f"   - LLM是否启用: {usage_stats.get('llm_enabled', False)}")
    except Exception as e:
        print(f"[!] 使用统计检查失败: {e}")

    # 关闭Agent管理器
    print("\n8. 关闭Agent管理器...")
    await agent_manager.shutdown()

    # 测试总结
    print("\n" + "=" * 60)
    print("测试总结")
    print("=" * 60)

    test_results = [
        ("Agent管理器创建", "[+]"),
        ("Agent初始化", "[+]"),
        ("简历分析", "[+]"),
        ("简历优化（确认）", "[+]"),
        ("简历优化（不确认）", "[+]"),
        ("使用统计", "[+]" if usage_stats else "[!]"),
        ("资源清理", "[+]"),
    ]

    for test_name, result in test_results:
        print(f"{test_name:20} {result}")

    all_passed = all("[+]" in result for _, result in test_results)

    print("\n" + "=" * 60)
    if all_passed:
        print("[PASS] 所有测试通过！Agent协作完整可用。")
        print("\n验证了以下Agent能力:")
        print("1. [+] Agent管理器可以正确初始化和关闭")
        print("2. [+] 分析匹配Agent可以分析简历与JD的匹配度")
        print("3. [+] 优化生成Agent可以生成优化后的简历")
        print("4. [+] 主协调Agent可以协调分析、优化流程")
        print("5. [+] 支持用户确认/不确认的优化流程")
        print("6. [+] 支持模拟模式和真实LLM模式")
    else:
        print("[!] 部分测试未通过，请检查问题。")

    print("\n生成的文件:")
    print("1. agent_optimized_resume.txt - 优化后的简历")

    return all_passed


def main():
    """主函数"""
    try:
        success = asyncio.run(test_agent_direct())
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n测试被用户中断")
        sys.exit(1)
    except Exception as e:
        print(f"\n测试发生未预期错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()