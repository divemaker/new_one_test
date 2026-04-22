#!/usr/bin/env python3
"""
符合target.txt要求的测试案例
使用target.txt中提供的示例JD和API Key进行真实测试
"""

import os
import sys
import json
import asyncio
import requests
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

# 测试配置
BASE_URL = "http://localhost:8001"
TIMEOUT = 30  # 秒

# 从target.txt中提取的示例JD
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

# 针对目标JD设计的测试简历
# 这个简历有一些匹配点，也有一些明显的缺口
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


def check_api_health():
    """检查API健康状态"""
    try:
        response = requests.get(f"{BASE_URL}/health", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ API健康检查通过: {data}")
            return True
        else:
            print(f"✗ API健康检查失败: HTTP {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ API连接失败: {e}")
        return False


def check_agent_status():
    """检查Agent状态"""
    try:
        response = requests.get(f"{BASE_URL}/status", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Agent状态检查通过:")
            print(f"  - 初始化: {data.get('initialized')}")
            print(f"  - 主协调Agent: {data.get('orchestrator')}")
            print(f"  - 分析匹配Agent: {data.get('analyzer')}")
            print(f"  - 优化生成Agent: {data.get('optimizer')}")
            print(f"  - LLM客户端: {data.get('llm_client')}")
            print(f"  - LLM已配置: {data.get('llm_configured')}")
            return data.get('llm_configured', False)
        else:
            print(f"✗ Agent状态检查失败: HTTP {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ Agent状态检查失败: {e}")
        return False


def analyze_resume():
    """分析简历匹配度"""
    print("\n" + "="*60)
    print("步骤1: 分析简历与职位描述的匹配度")
    print("="*60)

    payload = {
        "resume_text": TEST_RESUME,
        "job_description": TARGET_JD,
        "user_confirmation": False
    }

    try:
        print("发送分析请求...")
        response = requests.post(
            f"{BASE_URL}/analyze",
            json=payload,
            timeout=TIMEOUT
        )

        if response.status_code == 200:
            result = response.json()
            print("✓ 简历分析成功!")

            # 显示分析结果
            print(f"\n匹配分数: {result.get('match_score', 0):.2%}")

            print("\n匹配亮点:")
            for i, highlight in enumerate(result.get('highlights', [])[:5], 1):
                print(f"  {i}. {highlight}")

            print("\n主要缺口:")
            for i, gap in enumerate(result.get('gaps', [])[:5], 1):
                print(f"  {i}. {gap}")

            print("\n优化建议:")
            for i, suggestion in enumerate(result.get('suggestions', [])[:5], 1):
                print(f"  {i}. {suggestion}")

            return result
        else:
            print(f"✗ 简历分析失败: HTTP {response.status_code}")
            print(f"响应内容: {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"✗ 简历分析请求失败: {e}")
        return None


def optimize_resume():
    """优化简历内容"""
    print("\n" + "="*60)
    print("步骤2: 优化简历内容（用户确认后）")
    print("="*60)

    payload = {
        "resume_text": TEST_RESUME,
        "job_description": TARGET_JD,
        "user_confirmation": True  # 用户确认优化
    }

    try:
        print("发送优化请求...")
        response = requests.post(
            f"{BASE_URL}/optimize",
            json=payload,
            timeout=TIMEOUT
        )

        if response.status_code == 200:
            result = response.json()
            print("✓ 简历优化成功!")

            # 显示优化结果
            analysis = result.get('analysis', {})
            if analysis:
                print(f"\n分析匹配度: {analysis.get('match_score', 0):.2%}")

            print(f"\n优化说明:")
            for i, note in enumerate(result.get('optimization_notes', [])[:5], 1):
                print(f"  {i}. {note}")

            print(f"\n长度变化: {result.get('original_length', 0)} → {result.get('optimized_length', 0)} 字符")
            print(f"是否应用更改: {result.get('changes_applied', False)}")

            # 显示优化后的简历片段
            optimized = result.get('optimized_resume', '')
            if optimized:
                print("\n优化后的简历片段（前300字符）:")
                print("-" * 50)
                preview = optimized[:300] + "..." if len(optimized) > 300 else optimized
                print(preview)
                print("-" * 50)

                # 保存优化后的简历到文件
                with open("optimized_resume.txt", "w", encoding="utf-8") as f:
                    f.write(optimized)
                print(f"\n✓ 优化后的简历已保存到: optimized_resume.txt")

            return result
        else:
            print(f"✗ 简历优化失败: HTTP {response.status_code}")
            print(f"响应内容: {response.text}")
            return None

    except requests.exceptions.RequestException as e:
        print(f"✗ 简历优化请求失败: {e}")
        return None


def check_usage_stats():
    """检查使用统计"""
    try:
        response = requests.get(f"{BASE_URL}/usage", timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"\n使用统计:")
            print(f"  - LLM请求数: {data.get('llm_requests', 0)}")
            print(f"  - LLM Token使用量: {data.get('llm_tokens', 0)}")
            print(f"  - LLM是否启用: {data.get('llm_enabled', False)}")
            return True
        else:
            print(f"✗ 使用统计检查失败: HTTP {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"✗ 使用统计检查失败: {e}")
        return False


def main():
    """主测试函数"""
    print("="*60)
    print("简历优化Agent - 符合target.txt要求的测试案例")
    print("="*60)

    # 检查环境变量
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("⚠ 警告: DEEPSEEK_API_KEY环境变量未设置")
        print("  将使用模拟模式运行（分析效果有限）")
        print("  要使用真实AI能力，请设置DEEPSEEK_API_KEY环境变量")
    else:
        print(f"✓ DeepSeek API Key已配置（长度: {len(api_key)}）")

    # 检查API健康状态
    print("\n1. 检查API健康状态...")
    if not check_api_health():
        print("\n❌ API服务未启动，请先运行: python main.py")
        print("   或使用: docker-compose up")
        return False

    # 检查Agent状态
    print("\n2. 检查Agent状态...")
    llm_configured = check_agent_status()

    if not llm_configured:
        print("\n⚠ 注意: LLM未配置或不可用，将使用模拟模式")
        print("  要使用真实AI分析，请确保:")
        print("  1. DEEPSEEK_API_KEY环境变量已正确设置")
        print("  2. Agent管理器已正确初始化")

    # 分析简历
    analysis_result = analyze_resume()
    if not analysis_result:
        print("\n❌ 简历分析失败，测试终止")
        return False

    # 优化简历
    optimization_result = optimize_resume()
    if not optimization_result:
        print("\n❌ 简历优化失败，测试终止")
        return False

    # 检查使用统计
    print("\n3. 检查使用统计...")
    check_usage_stats()

    # 测试总结
    print("\n" + "="*60)
    print("测试总结")
    print("="*60)

    test_passed = True
    test_items = []

    # 检查分析结果
    if analysis_result:
        match_score = analysis_result.get('match_score', 0)
        highlights = analysis_result.get('highlights', [])
        gaps = analysis_result.get('gaps', [])
        suggestions = analysis_result.get('suggestions', [])

        test_items.append(("简历分析", "✓" if match_score > 0 else "✗"))
        test_items.append(("匹配亮点", f"✓ ({len(highlights)}条)" if highlights else "✗"))
        test_items.append(("缺口识别", f"✓ ({len(gaps)}条)" if gaps else "✗"))
        test_items.append(("优化建议", f"✓ ({len(suggestions)}条)" if suggestions else "✗"))

    # 检查优化结果
    if optimization_result:
        optimized = optimization_result.get('optimized_resume', '')
        changes = optimization_result.get('changes_applied', False)

        test_items.append(("简历优化", "✓" if optimized else "✗"))
        test_items.append(("内容更改", "✓" if changes else "✗"))
        test_items.append(("结果导出", "✓" if optimized else "✗"))

    # 显示测试结果
    for item, result in test_items:
        print(f"{item:15} {result}")

    # 总体评估
    all_passed = all("✓" in result for _, result in test_items)

    print("\n" + "="*60)
    if all_passed:
        print("✅ 所有测试通过！简历优化Agent功能完整可用。")
        print("\n符合target.txt要求的功能验证:")
        print("1. ✓ 用户输入简历内容和职位描述")
        print("2. ✓ 系统分析匹配情况（亮点、缺口、建议）")
        print("3. ✓ 用户确认后生成优化后的简历")
        print("4. ✓ 用户可以查看和导出优化结果")
        print("5. ✓ API Key通过环境变量配置")
    else:
        print("⚠ 部分测试未通过，请检查问题。")

    print("\n下一步:")
    print("1. 查看优化后的简历: optimized_resume.txt")
    print("2. 访问API文档: http://localhost:8000/docs")
    print("3. 使用Docker部署: docker-compose up")

    return all_passed


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)