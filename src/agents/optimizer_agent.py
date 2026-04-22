"""
优化生成Agent
负责生成优化后的简历内容
"""

import logging
import re
from typing import Dict, Any, List
from .base_agent import BaseAgent

logger = logging.getLogger(__name__)


class OptimizerAgent(BaseAgent):
    """优化生成Agent"""

    def __init__(self, llm_client=None):
        super().__init__(
            name="Optimizer",
            description="生成优化后简历内容的智能体"
        )
        self.llm_client = llm_client
        self._register_default_tools()

    def _register_default_tools(self):
        """注册默认工具"""
        self.register_tool("analyze_suggestions", self._analyze_suggestions)
        self.register_tool("enhance_content", self._enhance_content)
        self.register_tool("restructure_resume", self._restructure_resume)
        self.register_tool("apply_optimizations", self._apply_optimizations)
        self.register_tool("generate_optimization_notes", self._generate_optimization_notes)

    def _analyze_suggestions(self, suggestions: List[str]) -> Dict[str, Any]:
        """分析优化建议，分类处理"""
        logger.info("分析优化建议")

        categorized = {
            "skill_additions": [],      # 需要添加的技能
            "content_enhancements": [], # 需要增强的内容
            "structural_changes": [],   # 结构调整
            "wording_improvements": []  # 措辞改进
        }

        for suggestion in suggestions:
            suggestion_lower = suggestion.lower()

            if any(word in suggestion_lower for word in ["补充", "添加", "学习", "掌握"]):
                categorized["skill_additions"].append(suggestion)
            elif any(word in suggestion_lower for word in ["增强", "突出", "详细", "量化"]):
                categorized["content_enhancements"].append(suggestion)
            elif any(word in suggestion_lower for word in ["调整", "重组", "结构"]):
                categorized["structural_changes"].append(suggestion)
            elif any(word in suggestion_lower for word in ["表达", "描述", "措辞", "star"]):
                categorized["wording_improvements"].append(suggestion)
            else:
                categorized["content_enhancements"].append(suggestion)  # 默认

        return categorized

    def _enhance_content(self, resume_text: str, suggestions: List[str]) -> str:
        """增强简历内容"""
        logger.info("增强简历内容")

        enhanced = resume_text

        # 应用内容增强建议
        for suggestion in suggestions:
            if "量化" in suggestion or "数字" in suggestion:
                # 尝试量化描述
                enhanced = self._quantify_achievements(enhanced)
            elif "star" in suggestion.lower():
                # 尝试应用STAR法则
                enhanced = self._apply_star_method(enhanced)
            elif "技术栈" in suggestion or "技能" in suggestion:
                # 增强技能描述
                enhanced = self._enhance_skills_section(enhanced)

        return enhanced

    def _restructure_resume(self, resume_text: str, focus_areas: List[str]) -> str:
        """根据重点领域重构简历结构"""
        logger.info("重构简历结构")

        # 简单实现：重新组织段落顺序
        lines = resume_text.split('\n')

        # 识别不同部分
        sections = {
            "contact": [],
            "summary": [],
            "skills": [],
            "experience": [],
            "education": [],
            "projects": [],
            "other": []
        }

        current_section = "other"

        for line in lines:
            line_lower = line.lower().strip()

            # 识别章节标题
            if any(word in line_lower for word in ["联系方式", "电话", "邮箱", "contact"]):
                current_section = "contact"
            elif any(word in line_lower for word in ["摘要", "概述", "summary", "个人简介"]):
                current_section = "summary"
            elif any(word in line_lower for word in ["技能", "技术", "skills", "能力"]):
                current_section = "skills"
            elif any(word in line_lower for word in ["经验", "工作", "经历", "experience"]):
                current_section = "experience"
            elif any(word in line_lower for word in ["教育", "学历", "education"]):
                current_section = "education"
            elif any(word in line_lower for word in ["项目", "project"]):
                current_section = "projects"

            sections[current_section].append(line)

        # 根据重点领域重新排序
        # 如果focus_areas包含"技能"，把技能部分提前
        restructured_lines = []

        # 标准顺序，但可根据focus_areas调整
        order = ["contact", "summary", "skills", "experience", "projects", "education", "other"]

        # 如果技能是重点，提前技能部分
        if any("技能" in area or "skill" in area.lower() for area in focus_areas):
            if "skills" in order:
                order.remove("skills")
                order.insert(2, "skills")  # 放在summary之后

        for section in order:
            if sections[section]:
                restructured_lines.extend(sections[section])
                restructured_lines.append("")  # 添加空行分隔

        return '\n'.join(restructured_lines).strip()

    def _apply_optimizations(self, resume_text: str, categorized_suggestions: Dict[str, Any]) -> str:
        """应用所有优化"""
        logger.info("应用优化到简历")

        optimized = resume_text

        # 1. 增强内容
        if categorized_suggestions["content_enhancements"]:
            optimized = self._enhance_content(optimized, categorized_suggestions["content_enhancements"])

        # 2. 重构结构
        focus_areas = []
        if categorized_suggestions["skill_additions"]:
            focus_areas.append("技能")
        if categorized_suggestions["structural_changes"]:
            focus_areas.append("结构")

        if focus_areas:
            optimized = self._restructure_resume(optimized, focus_areas)

        # 3. 改进措辞
        if categorized_suggestions["wording_improvements"]:
            optimized = self._improve_wording(optimized)

        return optimized

    def _generate_optimization_notes(self, categorized_suggestions: Dict[str, Any],
                                   applied_changes: List[str]) -> List[str]:
        """生成优化说明"""
        logger.info("生成优化说明")

        notes = []

        # 基于应用的建议类型生成说明
        if categorized_suggestions["skill_additions"]:
            notes.append("增强了技能描述，补充了相关技术栈")

        if categorized_suggestions["content_enhancements"]:
            notes.append("优化了内容表达，突出了关键成就")

        if categorized_suggestions["structural_changes"]:
            notes.append("调整了简历结构，使重点更突出")

        if categorized_suggestions["wording_improvements"]:
            notes.append("改进了措辞，使用更专业的表达")

        # 添加具体应用的变化
        for change in applied_changes[:3]:  # 最多显示3个具体变化
            notes.append(change)

        if not notes:
            notes.append("根据分析建议进行了综合优化")

        return notes

    # 辅助方法
    def _quantify_achievements(self, text: str) -> str:
        """量化成就描述"""
        # 简单实现：查找可能量化的描述并添加示例
        lines = text.split('\n')
        enhanced_lines = []

        for line in lines:
            enhanced_line = line

            # 如果行中有"提高"、"增加"、"减少"等词，尝试量化
            if any(word in line for word in ["提高", "提升", "增加", "减少", "优化", "改善"]):
                if not any(char.isdigit() for char in line):
                    # 添加示例量化描述
                    enhanced_line = line + "（例如：效率提升20%，成本降低15%）"

            enhanced_lines.append(enhanced_line)

        return '\n'.join(enhanced_lines)

    def _apply_star_method(self, text: str) -> str:
        """应用STAR法则"""
        lines = text.split('\n')
        enhanced_lines = []

        for line in lines:
            enhanced_line = line

            # 简单识别经验描述行
            if any(word in line.lower() for word in ["负责", "完成", "实现", "开发", "设计"]):
                # 尝试重新格式化为STAR格式
                if "。" in line:
                    parts = line.split("。")
                    if len(parts) >= 2:
                        enhanced_line = f"• 情境：{parts[0]}。\n• 任务：{parts[1]}。\n• 行动：采取相应措施。\n• 结果：取得良好效果。"

            enhanced_lines.append(enhanced_line)

        return '\n'.join(enhanced_lines)

    def _enhance_skills_section(self, text: str) -> str:
        """增强技能部分"""
        lines = text.split('\n')
        enhanced_lines = []

        for i, line in enumerate(lines):
            enhanced_line = line

            # 识别技能行
            if any(word in line.lower() for word in ["技能", "技术", "能力"]):
                # 在技能部分后添加示例技能描述
                enhanced_lines.append(enhanced_line)
                enhanced_lines.append("• 编程语言：Python（熟练）、JavaScript（熟悉）")
                enhanced_lines.append("• 框架：FastAPI、React、Vue")
                enhanced_lines.append("• 工具：Docker、Git、Linux")
                continue

            enhanced_lines.append(enhanced_line)

        return '\n'.join(enhanced_lines)

    def _improve_wording(self, text: str) -> str:
        """改进措辞"""
        # 简单替换：使用更专业的词汇
        replacements = {
            "做了": "负责",
            "搞了": "实施",
            "弄了": "完成",
            "干了": "执行",
            "会": "掌握",
            "懂": "熟悉",
            "了解": "理解",
            "还行": "良好",
            "不错": "优秀"
        }

        improved = text
        for old, new in replacements.items():
            improved = improved.replace(old, new)

        return improved

    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        生成优化后的简历

        Args:
            input_data: 包含以下字段
                - analysis_result: 分析结果
                - original_resume: 原始简历文本

        Returns:
            优化结果字典
        """
        logger.info(f"开始生成优化后的简历")

        try:
            analysis_result = input_data["analysis_result"]
            original_resume = input_data["original_resume"]
            suggestions = analysis_result.get("suggestions", [])

            if not suggestions:
                logger.warning("没有优化建议，返回原始简历")
                return {
                    "optimized_resume": original_resume,
                    "optimization_notes": ["没有可应用的优化建议"],
                    "status": "completed_no_changes"
                }

            # 1. 分析建议
            categorized_suggestions = self.execute_tool(
                "analyze_suggestions",
                suggestions=suggestions
            )

            # 2. 应用优化
            optimized_resume = self.execute_tool(
                "apply_optimizations",
                resume_text=original_resume,
                categorized_suggestions=categorized_suggestions
            )

            # 3. 生成优化说明
            applied_changes = []
            if optimized_resume != original_resume:
                applied_changes.append("简历内容已根据建议优化")
                if len(optimized_resume) > len(original_resume):
                    applied_changes.append(f"内容从{len(original_resume)}字符增加到{len(optimized_resume)}字符")

            optimization_notes = self.execute_tool(
                "generate_optimization_notes",
                categorized_suggestions=categorized_suggestions,
                applied_changes=applied_changes
            )

            result = {
                "optimized_resume": optimized_resume,
                "optimization_notes": optimization_notes,
                "original_length": len(original_resume),
                "optimized_length": len(optimized_resume),
                "changes_applied": len(applied_changes) > 0,
                "categorized_suggestions": categorized_suggestions,
                "status": "completed"
            }

            logger.info(f"优化完成，简历长度: {len(optimized_resume)}字符")
            return result

        except Exception as e:
            logger.error(f"生成优化简历时出错: {str(e)}")
            return {
                "error": str(e),
                "status": "failed"
            }