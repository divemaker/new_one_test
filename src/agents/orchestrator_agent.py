"""
主协调Agent
负责协调整个简历优化流程
"""

import logging
from typing import Dict, Any
from .base_agent import BaseAgent

logger = logging.getLogger(__name__)


class OrchestratorAgent(BaseAgent):
    """主协调Agent"""

    def __init__(self, analyzer_agent=None, optimizer_agent=None):
        super().__init__(
            name="Orchestrator",
            description="协调简历优化流程的主控制器"
        )
        self.analyzer_agent = analyzer_agent
        self.optimizer_agent = optimizer_agent
        self._register_default_tools()

    def _register_default_tools(self):
        """注册默认工具"""
        self.register_tool("validate_input", self._validate_input)
        self.register_tool("schedule_analysis", self._schedule_analysis)
        self.register_tool("schedule_optimization", self._schedule_optimization)
        self.register_tool("aggregate_results", self._aggregate_results)

    def _validate_input(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """验证输入数据"""
        logger.info("验证输入数据")

        if not resume_text or not job_description:
            raise ValueError("简历文本和职位描述不能为空")

        if len(resume_text.strip()) < 50:
            logger.warning("简历文本可能过短")

        if len(job_description.strip()) < 20:
            logger.warning("职位描述可能过短")

        return {
            "resume_length": len(resume_text),
            "jd_length": len(job_description),
            "is_valid": True
        }

    def _schedule_analysis(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        """调度分析任务"""
        logger.info("调度简历分析任务")

        if not self.analyzer_agent:
            raise RuntimeError("分析匹配Agent未配置")

        # 这里可以添加任务队列、优先级等逻辑
        analysis_task = {
            "resume_text": resume_text,
            "job_description": job_description,
            "status": "pending"
        }

        return analysis_task

    def _schedule_optimization(self, analysis_result: Dict[str, Any],
                              resume_text: str, user_confirmed: bool) -> Dict[str, Any]:
        """调度优化任务"""
        logger.info("调度简历优化任务")

        if not user_confirmed:
            raise ValueError("需要用户确认才能进行优化")

        if not self.optimizer_agent:
            raise RuntimeError("优化生成Agent未配置")

        optimization_task = {
            "analysis_result": analysis_result,
            "original_resume": resume_text,
            "status": "pending"
        }

        return optimization_task

    def _aggregate_results(self, analysis_result: Dict[str, Any],
                          optimization_result: Dict[str, Any]) -> Dict[str, Any]:
        """聚合分析结果和优化结果"""
        logger.info("聚合最终结果")

        return {
            "analysis": analysis_result,
            "optimization": optimization_result,
            "summary": {
                "match_score": analysis_result.get("match_score", 0),
                "optimization_applied": bool(optimization_result.get("optimized_resume")),
                "total_suggestions": len(analysis_result.get("suggestions", []))
            }
        }

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        处理简历优化请求

        Args:
            input_data: 包含以下字段
                - resume_text: 简历文本
                - job_description: 职位描述文本
                - user_confirmation: 用户是否确认优化（布尔值）

        Returns:
            处理结果字典
        """
        logger.info(f"开始处理简历优化请求")

        try:
            # 1. 验证输入
            validation = self.execute_tool(
                "validate_input",
                resume_text=input_data["resume_text"],
                job_description=input_data["job_description"]
            )

            if not validation["is_valid"]:
                return {"error": "输入数据无效", "validation": validation}

            # 2. 调度分析
            analysis_task = self.execute_tool(
                "schedule_analysis",
                resume_text=input_data["resume_text"],
                job_description=input_data["job_description"]
            )

            # 3. 执行分析（调用分析匹配Agent）
            if self.analyzer_agent:
                analysis_result = await self.analyzer_agent.process({
                    "resume_text": input_data["resume_text"],
                    "job_description": input_data["job_description"]
                })
                analysis_task["status"] = "completed"
                analysis_task["result"] = analysis_result
            else:
                analysis_result = {"error": "分析匹配Agent不可用"}

            # 4. 如果用户确认，调度并执行优化
            optimization_result = {}
            if input_data.get("user_confirmation", False):
                optimization_task = self.execute_tool(
                    "schedule_optimization",
                    analysis_result=analysis_result,
                    resume_text=input_data["resume_text"],
                    user_confirmed=input_data["user_confirmation"]
                )

                if self.optimizer_agent:
                    optimization_result = await self.optimizer_agent.process({
                        "analysis_result": analysis_result,
                        "original_resume": input_data["resume_text"]
                    })
                    optimization_task["status"] = "completed"
                    optimization_task["result"] = optimization_result
                else:
                    optimization_result = {"error": "优化生成Agent不可用"}

            # 5. 聚合结果
            final_result = self.execute_tool(
                "aggregate_results",
                analysis_result=analysis_result,
                optimization_result=optimization_result
            )

            logger.info("简历优化请求处理完成")
            return final_result

        except Exception as e:
            logger.error(f"处理简历优化请求时出错: {str(e)}")
            return {
                "error": str(e),
                "status": "failed"
            }