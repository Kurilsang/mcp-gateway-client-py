"""
代理接口定义 - 对应Java的proxy-api层
"""
from abc import ABC, abstractmethod
from typing import Dict, Any


class IOpenAiApiProxy(ABC):
    """OpenAI API代理接口"""
    
    @abstractmethod
    async def completions(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """聊天完成接口"""
        pass


class IMcpClient(ABC):
    """MCP客户端接口"""
    
    @abstractmethod
    async def initialize(self) -> Dict[str, Any]:
        """初始化MCP连接"""
        pass
    
    @abstractmethod
    async def get_tools(self) -> list:
        """获取可用工具列表"""
        pass
    
    @abstractmethod
    async def call_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """调用MCP工具"""
        pass
    
    @abstractmethod
    async def close(self):
        """关闭连接"""
        pass


class IChatClient(ABC):
    """聊天客户端接口"""
    
    @abstractmethod
    async def prompt(self, message: str) -> Dict[str, Any]:
        """发送提示消息"""
        pass
    
    @abstractmethod
    async def call(self, message: str) -> str:
        """简化调用方法"""
        pass
    
    @abstractmethod
    async def close(self):
        """关闭连接"""
        pass