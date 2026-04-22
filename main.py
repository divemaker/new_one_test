#!/usr/bin/env python3
"""
简历优化 Agent 应用主程序
"""

import os
import asyncio
import logging
from contextlib import asynccontextmanager
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 加载环境变量
load_dotenv()

# 全局Agent管理器
agent_manager = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    应用生命周期管理
    """
    global agent_manager

    # 启动时
    logger.info("启动简历优化Agent应用...")

    try:
        from src.agents.agent_manager import AgentManager
        agent_manager = AgentManager()
        await agent_manager.initialize()
        logger.info("Agent管理器初始化完成")
    except Exception as e:
        logger.error(f"Agent管理器初始化失败: {e}")
        agent_manager = None

    yield

    # 关闭时
    logger.info("关闭简历优化Agent应用...")
    if agent_manager:
        await agent_manager.shutdown()
        logger.info("Agent管理器已关闭")


# 创建FastAPI应用
app = FastAPI(
    title="简历优化 Agent",
    description="基于DeepSeek API的简历优化智能体应用",
    version="1.0.0",
    lifespan=lifespan
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据模型
class ResumeOptimizationRequest(BaseModel):
    resume_text: str
    job_description: str
    user_confirmation: bool = False


class AnalysisResult(BaseModel):
    highlights: list[str]
    gaps: list[str]
    suggestions: list[str]
    match_score: float
    resume_analysis: dict = {}
    jd_analysis: dict = {}
    status: str = "completed"


class OptimizationResult(BaseModel):
    optimized_resume: str
    analysis: AnalysisResult
    optimization_notes: list[str]
    original_length: int = 0
    optimized_length: int = 0
    changes_applied: bool = False
    status: str = "completed"


class AgentStatus(BaseModel):
    initialized: bool
    orchestrator: bool
    analyzer: bool
    optimizer: bool
    llm_client: bool
    llm_configured: bool


class UsageStats(BaseModel):
    llm_requests: int
    llm_tokens: int
    llm_enabled: bool

# 健康检查端点
@app.get("/")
async def root():
    return {"message": "简历优化 Agent 服务运行中", "status": "healthy"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "resume-optimization-agent"}

@app.get("/status", response_model=AgentStatus)
async def get_agent_status():
    """
    获取Agent状态
    """
    if not agent_manager:
        raise HTTPException(status_code=503, detail="Agent管理器未初始化")

    status = agent_manager.get_agent_status()
    return AgentStatus(**status)

@app.get("/usage", response_model=UsageStats)
async def get_usage_stats():
    """
    获取使用统计
    """
    if not agent_manager:
        raise HTTPException(status_code=503, detail="Agent管理器未初始化")

    stats = agent_manager.get_usage_stats()
    return UsageStats(**stats)

# 简历分析端点
@app.post("/analyze", response_model=AnalysisResult)
async def analyze_resume(request: ResumeOptimizationRequest):
    """
    分析简历与职位描述的匹配度
    """
    if not agent_manager:
        raise HTTPException(status_code=503, detail="Agent管理器未初始化")

    try:
        # 调用Agent管理器进行分析
        result = await agent_manager.analyze_resume(
            resume_text=request.resume_text,
            job_description=request.job_description
        )

        # 检查是否有错误
        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])

        # 转换为响应模型
        return AnalysisResult(
            highlights=result.get("highlights", []),
            gaps=result.get("gaps", []),
            suggestions=result.get("suggestions", []),
            match_score=result.get("match_score", 0.0),
            resume_analysis=result.get("resume_analysis", {}),
            jd_analysis=result.get("jd_analysis", {}),
            status=result.get("status", "completed")
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"简历分析失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"简历分析失败: {str(e)}")

# 简历优化端点
@app.post("/optimize", response_model=OptimizationResult)
async def optimize_resume(request: ResumeOptimizationRequest):
    """
    优化简历内容
    """
    if not request.user_confirmation:
        raise HTTPException(
            status_code=400,
            detail="需要用户确认才能进行优化"
        )

    if not agent_manager:
        raise HTTPException(status_code=503, detail="Agent管理器未初始化")

    try:
        # 调用Agent管理器进行优化
        result = await agent_manager.optimize_resume(
            resume_text=request.resume_text,
            job_description=request.job_description,
            user_confirmation=request.user_confirmation
        )

        # 检查是否有错误
        if "error" in result:
            raise HTTPException(status_code=500, detail=result["error"])

        # 提取分析结果和优化结果
        analysis_data = result.get("analysis", {})
        optimization_data = result.get("optimization", {})

        # 创建分析结果对象
        analysis_result = AnalysisResult(
            highlights=analysis_data.get("highlights", []),
            gaps=analysis_data.get("gaps", []),
            suggestions=analysis_data.get("suggestions", []),
            match_score=analysis_data.get("match_score", 0.0),
            resume_analysis=analysis_data.get("resume_analysis", {}),
            jd_analysis=analysis_data.get("jd_analysis", {}),
            status=analysis_data.get("status", "completed")
        )

        # 创建优化结果对象
        return OptimizationResult(
            optimized_resume=optimization_data.get("optimized_resume", request.resume_text),
            analysis=analysis_result,
            optimization_notes=optimization_data.get("optimization_notes", []),
            original_length=optimization_data.get("original_length", len(request.resume_text)),
            optimized_length=optimization_data.get("optimized_length", len(request.resume_text)),
            changes_applied=optimization_data.get("changes_applied", False),
            status=optimization_data.get("status", "completed")
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"简历优化失败: {str(e)}")
        raise HTTPException(status_code=500, detail=f"简历优化失败: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    host = os.getenv("APP_HOST", "0.0.0.0")
    port = int(os.getenv("APP_PORT", 8000))
    uvicorn.run(app, host=host, port=port)