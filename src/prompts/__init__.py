"""
Prompt模板模块
包含各种LLM提示词模板
"""

from .resume_prompts import (
    ANALYSIS_PROMPT,
    OPTIMIZATION_PROMPT,
    EXTRACTION_PROMPT
)

__all__ = [
    "ANALYSIS_PROMPT",
    "OPTIMIZATION_PROMPT",
    "EXTRACTION_PROMPT"
]