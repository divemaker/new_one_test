"""
基础测试
"""

import pytest
import asyncio
from src.tools.text_tools import clean_text, extract_keywords, calculate_similarity


def test_clean_text():
    """测试文本清理"""
    text = "   Hello   World  !  "
    cleaned = clean_text(text)
    assert cleaned == "Hello World !"
    assert "  " not in cleaned


def test_extract_keywords():
    """测试关键词提取"""
    text = "Python programming and machine learning with deep learning"
    keywords = extract_keywords(text, top_n=5)
    assert len(keywords) <= 5
    assert "python" in [k.lower() for k in keywords]
    assert "learning" in [k.lower() for k in keywords]


def test_calculate_similarity():
    """测试相似度计算"""
    text1 = "Python programming and machine learning"
    text2 = "Python coding and deep learning"
    similarity = calculate_similarity(text1, text2)
    assert 0 <= similarity <= 1
    assert isinstance(similarity, float)


def test_empty_text():
    """测试空文本处理"""
    assert clean_text("") == ""
    assert extract_keywords("", top_n=5) == []
    assert calculate_similarity("", "test") == 0.0
    assert calculate_similarity("test", "") == 0.0
    assert calculate_similarity("", "") == 0.0


if __name__ == "__main__":
    # 运行测试
    test_clean_text()
    print("✓ test_clean_text passed")

    test_extract_keywords()
    print("✓ test_extract_keywords passed")

    test_calculate_similarity()
    print("✓ test_calculate_similarity passed")

    test_empty_text()
    print("✓ test_empty_text passed")

    print("\n所有测试通过！")