"""
Agent基类
定义所有Agent的通用接口和行为
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class BaseAgent(ABC):
    """Agent基类"""

    def __init__(self, name: str, description: str = ""):
        self.name = name
        self.description = description
        self.tools = {}
        self.state = {}

    def register_tool(self, tool_name: str, tool_func: callable):
        """注册工具函数"""
        self.tools[tool_name] = tool_func
        logger.debug(f"Agent {self.name} 注册工具: {tool_name}")

    def get_tool(self, tool_name: str) -> Optional[callable]:
        """获取工具函数"""
        return self.tools.get(tool_name)

    def execute_tool(self, tool_name: str, **kwargs) -> Any:
        """执行工具函数"""
        tool = self.get_tool(tool_name)
        if not tool:
            raise ValueError(f"工具 {tool_name} 未注册")

        logger.info(f"Agent {self.name} 执行工具: {tool_name}")
        try:
            result = tool(**kwargs)
            logger.debug(f"工具 {tool_name} 执行成功")
            return result
        except Exception as e:
            logger.error(f"工具 {tool_name} 执行失败: {str(e)}")
            raise

    @abstractmethod
    async def process(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        处理输入数据并返回结果
        子类必须实现此方法
        """
        pass

    def update_state(self, key: str, value: Any):
        """更新Agent状态"""
        self.state[key] = value

    def get_state(self, key: str, default: Any = None) -> Any:
        """获取Agent状态"""
        return self.state.get(key, default)

    def clear_state(self):
        """清除Agent状态"""
        self.state.clear()

    def __str__(self):
        return f"{self.name} Agent: {self.description}"