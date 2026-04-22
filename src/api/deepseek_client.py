"""
DeepSeek API客户端
"""

import os
import logging
import asyncio
from typing import Dict, Any, Optional, List
import httpx
from dotenv import load_dotenv

logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()


class DeepSeekClient:
    """DeepSeek API客户端"""

    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.api_base = os.getenv("DEEPSEEK_API_BASE", "https://api.deepseek.com")
        self.max_tokens = int(os.getenv("MAX_TOKENS", 4096))
        self.temperature = float(os.getenv("TEMPERATURE", 0.7))

        if not self.api_key:
            logger.warning("DEEPSEEK_API_KEY未设置，将使用模拟模式")

        self.client = httpx.AsyncClient(
            timeout=30.0,
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            } if self.api_key else {}
        )

        self.total_tokens_used = 0
        self.total_requests = 0

    async def close(self):
        """关闭HTTP客户端"""
        await self.client.aclose()

    async def chat_completion(self, messages: List[Dict[str, str]],
                            model: str = "deepseek-chat",
                            **kwargs) -> Dict[str, Any]:
        """
        调用DeepSeek聊天补全API

        Args:
            messages: 消息列表，格式为[{"role": "user", "content": "..."}]
            model: 模型名称，默认为deepseek-chat
            **kwargs: 其他API参数

        Returns:
            API响应字典
        """
        self.total_requests += 1

        # 如果没有API Key，使用模拟响应
        if not self.api_key:
            logger.warning("使用模拟模式（无API Key）")
            return self._mock_response(messages)

        url = f"{self.api_base}/chat/completions"

        data = {
            "model": model,
            "messages": messages,
            "max_tokens": kwargs.get("max_tokens", self.max_tokens),
            "temperature": kwargs.get("temperature", self.temperature),
            "stream": False
        }

        # 添加可选参数
        optional_params = ["top_p", "frequency_penalty", "presence_penalty", "stop"]
        for param in optional_params:
            if param in kwargs:
                data[param] = kwargs[param]

        try:
            logger.info(f"调用DeepSeek API: {model}, 消息数: {len(messages)}")
            response = await self.client.post(url, json=data)
            response.raise_for_status()

            result = response.json()
            self._update_token_usage(result)

            logger.debug(f"API调用成功，使用token: {result.get('usage', {}).get('total_tokens', 0)}")
            return result

        except httpx.HTTPStatusError as e:
            logger.error(f"DeepSeek API HTTP错误: {e.response.status_code} - {e.response.text}")
            raise
        except Exception as e:
            logger.error(f"DeepSeek API调用失败: {str(e)}")
            raise

    async def analyze_resume(self, resume_text: str, job_description: str,
                           prompt_template: str) -> Dict[str, Any]:
        """
        分析简历与职位描述的匹配度

        Args:
            resume_text: 简历文本
            job_description: 职位描述文本
            prompt_template: 提示词模板

        Returns:
            分析结果
        """
        prompt = prompt_template.format(
            resume_text=resume_text,
            job_description=job_description
        )

        messages = [
            {"role": "system", "content": "你是一个专业的简历优化专家，擅长分析简历与职位要求的匹配度。"},
            {"role": "user", "content": prompt}
        ]

        try:
            response = await self.chat_completion(messages)
            content = response["choices"][0]["message"]["content"]

            # 解析响应内容（这里需要根据实际响应格式调整）
            return self._parse_analysis_response(content)

        except Exception as e:
            logger.error(f"简历分析失败: {str(e)}")
            return {
                "error": str(e),
                "highlights": [],
                "gaps": [],
                "suggestions": [],
                "match_score": 0.0
            }

    async def optimize_resume(self, resume_text: str, analysis_result: Dict[str, Any],
                            prompt_template: str) -> Dict[str, Any]:
        """
        优化简历内容

        Args:
            resume_text: 原始简历文本
            analysis_result: 分析结果
            prompt_template: 提示词模板

        Returns:
            优化结果
        """
        prompt = prompt_template.format(
            resume_text=resume_text,
            analysis_result=analysis_result
        )

        messages = [
            {"role": "system", "content": "你是一个专业的简历优化专家，擅长根据分析建议优化简历内容。"},
            {"role": "user", "content": prompt}
        ]

        try:
            response = await self.chat_completion(messages)
            content = response["choices"][0]["message"]["content"]

            return {
                "optimized_resume": content,
                "optimization_notes": ["基于AI分析优化了简历内容"],
                "ai_generated": True
            }

        except Exception as e:
            logger.error(f"简历优化失败: {str(e)}")
            return {
                "error": str(e),
                "optimized_resume": resume_text,  # 返回原始简历
                "optimization_notes": ["优化失败，返回原始简历"]
            }

    def _parse_analysis_response(self, content: str) -> Dict[str, Any]:
        """
        解析分析响应内容

        期望格式：
        匹配亮点：
        1. ...
        2. ...

        主要缺口：
        1. ...
        2. ...

        优化建议：
        1. ...
        2. ...

        匹配分数：0.75
        """
        result = {
            "highlights": [],
            "gaps": [],
            "suggestions": [],
            "match_score": 0.0
        }

        try:
            lines = content.split('\n')
            current_section = None

            for line in lines:
                line = line.strip()

                if "匹配亮点" in line:
                    current_section = "highlights"
                    continue
                elif "主要缺口" in line or "技能缺口" in line:
                    current_section = "gaps"
                    continue
                elif "优化建议" in line:
                    current_section = "suggestions"
                    continue
                elif "匹配分数" in line or "匹配度" in line:
                    # 提取分数
                    import re
                    match = re.search(r"[\d.]+", line)
                    if match:
                        result["match_score"] = float(match.group())
                    continue

                # 收集列表项
                if current_section and (line.startswith(("•", "-", "*", "1.", "2.", "3.")) or line):
                    # 清理列表标记
                    clean_line = re.sub(r"^[•\-*\d.\s]+", "", line).strip()
                    if clean_line:
                        result[current_section].append(clean_line)

            # 如果没有解析到分数，尝试计算
            if result["match_score"] == 0.0:
                result["match_score"] = self._calculate_estimated_score(result)

        except Exception as e:
            logger.error(f"解析分析响应失败: {str(e)}")
            # 返回默认结果

        return result

    def _calculate_estimated_score(self, result: Dict[str, Any]) -> float:
        """估算匹配分数"""
        highlights = len(result["highlights"])
        gaps = len(result["gaps"])

        if highlights + gaps == 0:
            return 0.5

        # 简单估算：亮点数 / (亮点数 + 缺口数)
        score = highlights / (highlights + gaps)
        return min(score, 1.0)

    def _update_token_usage(self, response: Dict[str, Any]):
        """更新token使用统计"""
        usage = response.get("usage", {})
        tokens = usage.get("total_tokens", 0)
        self.total_tokens_used += tokens

    def _mock_response(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """模拟API响应（用于测试或无API Key时）"""
        logger.info("生成模拟响应")

        # 模拟思考过程
        user_content = messages[-1]["content"] if messages else ""

        # 根据用户输入生成模拟响应
        if "分析" in user_content or "匹配" in user_content:
            content = """匹配亮点：
1. 具备Python编程经验
2. 了解AI和机器学习基础知识
3. 有项目开发经验

主要缺口：
1. 缺少向量数据库使用经验
2. 无大型分布式系统经验
3. 对RAG技术了解不深

优化建议：
1. 补充向量数据库学习项目
2. 详细描述现有项目中的技术难点
3. 学习分布式系统基础知识

匹配分数：0.65"""
        elif "优化" in user_content:
            content = """优化后的简历：

张三
Python开发工程师

技能：
• Python编程（3年经验）
• FastAPI框架开发
• 机器学习基础
• Docker容器化

项目经验：
1. 智能客服系统：使用Python和FastAPI开发，集成LLM实现智能问答
2. 数据分析平台：使用Pandas和Matplotlib进行数据可视化

教育背景：
XX大学 计算机科学 本科"""
        else:
            content = "这是一个模拟响应。请配置DEEPSEEK_API_KEY环境变量以使用真实AI服务。"

        return {
            "id": "mock_resp_123",
            "object": "chat.completion",
            "created": 1234567890,
            "model": "deepseek-chat",
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": content
                    },
                    "finish_reason": "stop"
                }
            ],
            "usage": {
                "prompt_tokens": 100,
                "completion_tokens": 200,
                "total_tokens": 300
            }
        }

    def get_usage_stats(self) -> Dict[str, Any]:
        """获取使用统计"""
        return {
            "total_requests": self.total_requests,
            "total_tokens_used": self.total_tokens_used,
            "api_key_configured": bool(self.api_key)
        }