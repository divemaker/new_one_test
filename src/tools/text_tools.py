"""
文本处理工具函数
"""

import re
import logging
from typing import List, Set, Dict, Any, Tuple
from collections import Counter

logger = logging.getLogger(__name__)


def clean_text(text: str) -> str:
    """
    清理文本：移除多余空格、换行符等
    """
    if not text:
        return ""

    # 替换多种空白字符为单个空格
    text = re.sub(r'\s+', ' ', text)
    # 移除首尾空格
    text = text.strip()
    # 标准化标点符号周围的空格
    text = re.sub(r'\s*([,.!?;:])\s*', r'\1 ', text)

    return text


def normalize_text(text: str) -> str:
    """
    标准化文本：统一大小写、全角半角等
    """
    if not text:
        return ""

    # 全角转半角
    text = str(text)
    text = text.replace('，', ',')
    text = text.replace('。', '.')
    text = text.replace('！', '!')
    text = text.replace('？', '?')
    text = text.replace('；', ';')
    text = text.replace('：', ':')
    text = text.replace('（', '(')
    text = text.replace('）', ')')
    text = text.replace('【', '[')
    text = text.replace('】', ']')
    text = text.replace('「', '"')
    text = text.replace('」', '"')

    # 统一换行符
    text = text.replace('\r\n', '\n').replace('\r', '\n')

    # 转换为小写（可选，根据需求）
    # text = text.lower()

    return text


def extract_keywords(text: str, top_n: int = 20) -> List[str]:
    """
    提取文本中的关键词（简单实现）
    """
    # 移除标点符号
    text = re.sub(r'[^\w\s]', ' ', text.lower())

    # 分割单词
    words = text.split()

    # 过滤停用词（简单列表）
    stop_words = {
        '的', '了', '在', '是', '我', '有', '和', '就', '不', '人', '都', '一', '一个',
        '上', '也', '很', '到', '说', '要', '去', '你', '会', '着', '没有', '看', '好',
        '自己', '这', 'the', 'and', 'of', 'to', 'a', 'in', 'is', 'that', 'for', 'it',
        'with', 'as', 'on', 'was', 'be', 'are', 'this', 'by', 'or', 'from', 'at'
    }

    filtered_words = [word for word in words if word not in stop_words and len(word) > 1]

    # 统计词频
    word_counts = Counter(filtered_words)

    # 获取最常见的词
    common_words = word_counts.most_common(top_n)

    return [word for word, count in common_words]


def calculate_similarity(text1: str, text2: str) -> float:
    """
    计算两个文本的相似度（基于Jaccard相似度）
    """
    if not text1 or not text2:
        return 0.0

    # 提取关键词
    words1 = set(extract_keywords(text1, 50))
    words2 = set(extract_keywords(text2, 50))

    if not words1 and not words2:
        return 0.0

    # Jaccard相似度
    intersection = len(words1.intersection(words2))
    union = len(words1.union(words2))

    if union == 0:
        return 0.0

    return intersection / union


def split_into_sections(text: str) -> Dict[str, List[str]]:
    """
    将简历文本分割为不同章节
    """
    sections = {
        "personal_info": [],
        "summary": [],
        "skills": [],
        "experience": [],
        "education": [],
        "projects": [],
        "certifications": [],
        "other": []
    }

    lines = text.split('\n')
    current_section = "other"

    # 定义章节关键词映射
    section_keywords = {
        "personal_info": ["姓名", "电话", "邮箱", "地址", "联系方式", "contact"],
        "summary": ["摘要", "概述", "个人简介", "summary", "objective", "profile"],
        "skills": ["技能", "技术", "能力", "skills", "technologies", "expertise"],
        "experience": ["经验", "工作", "经历", "employment", "experience", "工作经历"],
        "education": ["教育", "学历", "背景", "education", "academic"],
        "projects": ["项目", "project", "portfolio"],
        "certifications": ["证书", "认证", "奖项", "certification", "award", "honor"]
    }

    for line in lines:
        line_lower = line.lower().strip()

        # 检查是否为章节标题
        section_found = False
        for section, keywords in section_keywords.items():
            if any(keyword in line_lower for keyword in keywords):
                current_section = section
                section_found = True
                break

        # 如果不是章节标题，添加到当前章节
        if not section_found and line.strip():
            sections[current_section].append(line.strip())

    # 清理空章节
    for section in list(sections.keys()):
        if not sections[section]:
            del sections[section]

    return sections


def find_common_phrases(text1: str, text2: str, min_length: int = 3) -> List[str]:
    """
    查找两个文本中的共同短语
    """
    # 简单实现：查找共同的长单词
    words1 = set(re.findall(r'\b\w{%d,}\b' % min_length, text1.lower()))
    words2 = set(re.findall(r'\b\w{%d,}\b' % min_length, text2.lower()))

    common_words = list(words1.intersection(words2))
    return common_words


def count_words(text: str) -> int:
    """统计文本中的单词数"""
    words = re.findall(r'\b\w+\b', text)
    return len(words)


def estimate_reading_time(text: str, words_per_minute: int = 200) -> float:
    """估算阅读时间（分钟）"""
    word_count = count_words(text)
    return word_count / words_per_minute


def highlight_keywords(text: str, keywords: List[str]) -> str:
    """
    在文本中高亮显示关键词
    """
    if not keywords:
        return text

    # 创建正则表达式模式
    pattern = r'\b(' + '|'.join(re.escape(keyword) for keyword in keywords) + r')\b'

    # 高亮显示（用**包围）
    highlighted = re.sub(pattern, r'**\1**', text, flags=re.IGNORECASE)

    return highlighted


def remove_sensitive_info(text: str) -> str:
    """
    移除敏感信息（简单实现）
    """
    # 移除邮箱
    text = re.sub(r'\b[\w\.-]+@[\w\.-]+\.\w+\b', '[EMAIL]', text)

    # 移除电话号码（简单匹配）
    text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE]', text)

    # 移除身份证号（简单匹配）
    text = re.sub(r'\b\d{17}[\dXx]\b', '[ID]', text)

    return text