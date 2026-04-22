"""
分析匹配Agent
负责分析简历与职位描述的匹配度
"""

import logging
from typing import Dict, Any, List
from .base_agent import BaseAgent

logger = logging.getLogger(__name__)


class AnalyzerAgent(BaseAgent):
    """分析匹配Agent"""

    def __init__(self, llm_client=None):
        super().__init__(
            name="Analyzer",
            description="分析简历与职位描述匹配度的智能体"
        )
        self.llm_client = llm_client
        self._register_default_tools()

    def _register_default_tools(self):
        """注册默认工具"""
        self.register_tool("extract_resume_info", self._extract_resume_info)
        self.register_tool("extract_jd_requirements", self._extract_jd_requirements)
        self.register_tool("calculate_match_score", self._calculate_match_score)
        self.register_tool("identify_gaps", self._identify_gaps)
        self.register_tool("find_highlights", self._find_highlights)
        self.register_tool("generate_suggestions", self._generate_suggestions)

    def _extract_resume_info(self, resume_text: str) -> Dict[str, Any]:
        """从简历文本中提取结构化信息"""
        logger.info("提取简历信息")

        # 这里可以调用LLM进行更智能的提取
        # 暂时使用简单规则

        info = {
            "skills": [],
            "experiences": [],
            "education": [],
            "projects": [],
            "summary": ""
        }

        # 简单关键词提取（实际应使用更复杂的方法）
        tech_keywords = ["python", "java", "javascript", "ai", "machine learning",
                        "deep learning", "sql", "docker", "kubernetes", "fastapi",
                        "react", "vue", "typescript", "llm", "agent"]

        found_skills = []
        for keyword in tech_keywords:
            if keyword.lower() in resume_text.lower():
                found_skills.append(keyword)

        info["skills"] = found_skills

        # 提取经验部分（简单实现）
        lines = resume_text.split('\n')
        experience_lines = [line for line in lines if any(
            word in line.lower() for word in ["经验", "工作", "实习", "项目", "负责"]
        )]

        info["experiences"] = experience_lines[:5]  # 取前5行

        return info

    def _extract_jd_requirements(self, jd_text: str) -> Dict[str, Any]:
        """从职位描述中提取要求"""
        logger.info("提取职位描述要求")

        requirements = {
            "required_skills": [],
            "preferred_skills": [],
            "responsibilities": [],
            "qualifications": []
        }

        # 简单关键词提取
        tech_keywords = ["python", "java", "javascript", "ai", "machine learning",
                        "deep learning", "sql", "docker", "kubernetes", "fastapi",
                        "react", "vue", "typescript", "llm", "agent", "向量数据库",
                        "rag", "智能体"]

        found_skills = []
        for keyword in tech_keywords:
            if keyword.lower() in jd_text.lower():
                found_skills.append(keyword)

        requirements["required_skills"] = found_skills

        # 提取职责部分
        lines = jd_text.split('\n')
        responsibility_lines = [line for line in lines if any(
            word in line.lower() for word in ["职责", "负责", "要求", "需要", "必须"]
        )]

        requirements["responsibilities"] = responsibility_lines[:10]

        return requirements

    def _calculate_match_score(self, resume_info: Dict[str, Any],
                              jd_requirements: Dict[str, Any]) -> float:
        """计算匹配度分数"""
        logger.info("计算匹配度分数")

        resume_skills = set(resume_info.get("skills", []))
        required_skills = set(jd_requirements.get("required_skills", []))

        if not required_skills:
            return 0.5  # 如果没有明确要求，返回中等分数

        # 简单匹配度计算：共同技能数 / 要求技能数
        common_skills = resume_skills.intersection(required_skills)
        match_ratio = len(common_skills) / len(required_skills)

        # 基础分数 + 额外加分
        base_score = min(match_ratio, 1.0)
        extra_score = min(len(common_skills) * 0.1, 0.3)  # 每匹配一个技能加0.1，最多0.3

        total_score = base_score + extra_score
        return min(total_score, 1.0)  # 确保不超过1.0

    def _identify_gaps(self, resume_info: Dict[str, Any],
                      jd_requirements: Dict[str, Any]) -> List[str]:
        """识别技能缺口"""
        logger.info("识别技能缺口")

        resume_skills = set(resume_info.get("skills", []))
        required_skills = set(jd_requirements.get("required_skills", []))

        gaps = list(required_skills - resume_skills)

        # 转换为更友好的描述
        gap_descriptions = []
        for gap in gaps[:5]:  # 最多显示5个主要缺口
            gap_descriptions.append(f"缺少{gap}相关经验或技能")

        return gap_descriptions

    def _find_highlights(self, resume_info: Dict[str, Any],
                        jd_requirements: Dict[str, Any]) -> List[str]:
        """找出匹配亮点"""
        logger.info("找出匹配亮点")

        resume_skills = set(resume_info.get("skills", []))
        required_skills = set(jd_requirements.get("required_skills", []))

        highlights = list(resume_skills.intersection(required_skills))

        # 转换为更友好的描述
        highlight_descriptions = []
        for highlight in highlights[:5]:  # 最多显示5个亮点
            highlight_descriptions.append(f"具备{highlight}相关技能")

        return highlight_descriptions

    def _generate_suggestions(self, gaps: List[str], highlights: List[str],
                             match_score: float) -> List[str]:
        """生成优化建议"""
        logger.info("生成优化建议")

        suggestions = []

        # 基于缺口的建议
        for gap in gaps[:3]:  # 针对前3个缺口生成建议
            if "python" in gap.lower():
                suggestions.append("补充Python项目经验，特别是与AI/Agent相关的项目")
            elif "ai" in gap.lower() or "llm" in gap.lower():
                suggestions.append("学习大语言模型基础知识，了解Prompt工程和Fine-tuning")
            elif "向量数据库" in gap:
                suggestions.append("学习向量数据库（如Pinecone、Weaviate）的基本使用")
            elif "docker" in gap.lower():
                suggestions.append("掌握Docker容器化技术，学习编写Dockerfile")
            else:
                suggestions.append(f"加强{gap}相关技能的学习和实践")

        # 基于匹配分数的建议
        if match_score < 0.3:
            suggestions.append("简历与目标岗位匹配度较低，建议调整求职方向或系统学习相关技能")
        elif match_score < 0.6:
            suggestions.append("匹配度中等，建议重点补充缺失的核心技能")
        else:
            suggestions.append("匹配度较高，建议进一步优化简历表达，突出相关经验")

        # 通用建议
        suggestions.append("使用STAR法则（情境-任务-行动-结果）描述项目经验")
        suggestions.append("量化工作成果，使用具体数字说明贡献")

        return suggestions[:5]  # 返回前5条建议

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        分析简历与职位描述的匹配度

        Args:
            input_data: 包含以下字段
                - resume_text: 简历文本
                - job_description: 职位描述文本

        Returns:
            分析结果字典
        """
        logger.info(f"开始分析简历匹配度")

        try:
            # 1. 提取简历信息
            resume_info = self.execute_tool(
                "extract_resume_info",
                resume_text=input_data["resume_text"]
            )

            # 2. 提取JD要求
            jd_requirements = self.execute_tool(
                "extract_jd_requirements",
                jd_text=input_data["job_description"]
            )

            # 3. 计算匹配度
            match_score = self.execute_tool(
                "calculate_match_score",
                resume_info=resume_info,
                jd_requirements=jd_requirements
            )

            # 4. 识别缺口
            gaps = self.execute_tool(
                "identify_gaps",
                resume_info=resume_info,
                jd_requirements=jd_requirements
            )

            # 5. 找出亮点
            highlights = self.execute_tool(
                "find_highlights",
                resume_info=resume_info,
                jd_requirements=jd_requirements
            )

            # 6. 生成建议
            suggestions = self.execute_tool(
                "generate_suggestions",
                gaps=gaps,
                highlights=highlights,
                match_score=match_score
            )

            result = {
                "match_score": round(match_score, 2),
                "highlights": highlights,
                "gaps": gaps,
                "suggestions": suggestions,
                "resume_analysis": resume_info,
                "jd_analysis": jd_requirements,
                "status": "completed"
            }

            logger.info(f"分析完成，匹配度: {match_score:.2f}")
            return result

        except Exception as e:
            logger.error(f"分析简历匹配度时出错: {str(e)}")
            return {
                "error": str(e),
                "status": "failed"
            }