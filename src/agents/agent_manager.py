"""
Agent管理器
负责创建和管理Agent实例
"""

import logging
from typing import Optional
from .orchestrator_agent import OrchestratorAgent
from .analyzer_agent import AnalyzerAgent
from .optimizer_agent import OptimizerAgent
from ..api.deepseek_client import DeepSeekClient

logger = logging.getLogger(__name__)


class AgentManager:
    """Agent管理器"""

    def __init__(self):
        self.orchestrator: Optional[OrchestratorAgent] = None
        self.analyzer: Optional[AnalyzerAgent] = None
        self.optimizer: Optional[OptimizerAgent] = None
        self.llm_client: Optional[DeepSeekClient] = None

        self._initialized = False

    async def initialize(self, use_llm: bool = True):
        """初始化所有Agent"""
        if self._initialized:
            logger.warning("Agent管理器已经初始化")
            return

        logger.info("初始化Agent管理器")

        # 初始化LLM客户端
        if use_llm:
            self.llm_client = DeepSeekClient()
            logger.info("DeepSeek客户端已初始化")
        else:
            self.llm_client = None
            logger.info("未使用LLM客户端，Agent将在模拟模式下运行")

        # 初始化分析匹配Agent
        self.analyzer = AnalyzerAgent(llm_client=self.llm_client)
        logger.info(f"分析匹配Agent已初始化: {self.analyzer}")

        # 初始化优化生成Agent
        self.optimizer = OptimizerAgent(llm_client=self.llm_client)
        logger.info(f"优化生成Agent已初始化: {self.optimizer}")

        # 初始化主协调Agent
        self.orchestrator = OrchestratorAgent(
            analyzer_agent=self.analyzer,
            optimizer_agent=self.optimizer
        )
        logger.info(f"主协调Agent已初始化: {self.orchestrator}")

        self._initialized = True
        logger.info("Agent管理器初始化完成")

    async def shutdown(self):
        """关闭所有Agent和资源"""
        logger.info("关闭Agent管理器")

        if self.llm_client:
            await self.llm_client.close()
            logger.info("DeepSeek客户端已关闭")

        self.orchestrator = None
        self.analyzer = None
        self.optimizer = None
        self.llm_client = None

        self._initialized = False
        logger.info("Agent管理器已关闭")

    def is_initialized(self) -> bool:
        """检查是否已初始化"""
        return self._initialized

    async def analyze_resume(self, resume_text: str, job_description: str) -> dict:
        """
        分析简历（快捷方法）
        """
        if not self._initialized or not self.analyzer:
            raise RuntimeError("Agent管理器未初始化")

        logger.info("执行简历分析")
        result = await self.analyzer.process({
            "resume_text": resume_text,
            "job_description": job_description
        })

        return result

    async def optimize_resume(self, resume_text: str, job_description: str,
                            user_confirmation: bool = True) -> dict:
        """
        优化简历（快捷方法）
        """
        if not self._initialized or not self.orchestrator:
            raise RuntimeError("Agent管理器未初始化")

        logger.info("执行简历优化")
        result = await self.orchestrator.process({
            "resume_text": resume_text,
            "job_description": job_description,
            "user_confirmation": user_confirmation
        })

        return result

    def get_agent_status(self) -> dict:
        """获取Agent状态"""
        return {
            "initialized": self._initialized,
            "orchestrator": bool(self.orchestrator),
            "analyzer": bool(self.analyzer),
            "optimizer": bool(self.optimizer),
            "llm_client": bool(self.llm_client),
            "llm_configured": bool(self.llm_client and self.llm_client.api_key) if self.llm_client else False
        }

    def get_usage_stats(self) -> dict:
        """获取使用统计"""
        if not self.llm_client:
            return {"llm_requests": 0, "llm_tokens": 0, "llm_enabled": False}

        stats = self.llm_client.get_usage_stats()
        stats["llm_enabled"] = True
        return stats


# 全局Agent管理器实例
_agent_manager: Optional[AgentManager] = None


async def get_agent_manager() -> AgentManager:
    """获取全局Agent管理器实例（单例）"""
    global _agent_manager

    if _agent_manager is None:
        _agent_manager = AgentManager()
        await _agent_manager.initialize()

    return _agent_manager


async def shutdown_agent_manager():
    """关闭全局Agent管理器"""
    global _agent_manager

    if _agent_manager:
        await _agent_manager.shutdown()
        _agent_manager = None