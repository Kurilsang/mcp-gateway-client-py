"""
MCP客户端服务实现
"""
import logging
from typing import Dict, Any, List, Optional
from src.api.proxy_api import IMcpClient
from src.app.config.client_config import ClientConfig
from src.app.config.settings import app_config

logger = logging.getLogger(__name__)


class McpClientService(IMcpClient):
    """MCP客户端服务实现"""
    
    def __init__(self, base_url: Optional[str] = None):
        self.base_url = base_url or app_config.MCP_BASE_URL
        self.client = ClientConfig.create_http_client()
        self.initialized = False
    
    async def initialize(self) -> Dict[str, Any]:
        """初始化MCP连接"""
        try:
            # 简单的健康检查，不连接SSE
            response = await self.client.get(f"{self.base_url}/mcp/health")
            response.raise_for_status()
            
            health_result = response.json()
            init_result = {"status": "connected", "health": health_result}
            self.initialized = True
            logger.info(f"MCP初始化成功: {init_result}")
            return init_result
            
        except Exception as e:
            logger.error(f"MCP初始化失败: {e}")
            raise
    
    async def get_tools(self) -> List[Dict[str, Any]]:
        """获取可用工具列表"""
        if not self.initialized:
            await self.initialize()
        
        try:
            response = await self.client.get(f"{self.base_url}/mcp/tools")
            response.raise_for_status()
            result = response.json()
            # 返回工具列表
            return result.get("tools", [])
        except Exception as e:
            logger.error(f"获取工具列表失败: {e}")
            return []
    
    async def call_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """调用MCP工具"""
        if not self.initialized:
            await self.initialize()
        
        try:
            payload = {
                "name": tool_name,
                "arguments": parameters
            }
            
            response = await self.client.post(
                f"{self.base_url}/mcp/tools/call",
                json=payload
            )
            response.raise_for_status()
            return response.json()
            
        except Exception as e:
            logger.error(f"调用工具失败: {e}")
            raise
    
    async def close(self):
        """关闭客户端连接"""
        await self.client.aclose()


class McpToolCallbackProvider:
    """MCP工具回调提供者，模拟Spring AI的工具回调机制"""
    
    def __init__(self, mcp_client: IMcpClient):
        self.mcp_client = mcp_client
        self._tools = None
    
    async def get_tool_callbacks(self) -> List[Dict[str, Any]]:
        """获取工具回调配置"""
        if self._tools is None:
            self._tools = await self.mcp_client.get_tools()
        
        # 转换为OpenAI工具格式
        tool_callbacks = []
        for tool in self._tools:
            callback = {
                "type": "function",
                "function": {
                    "name": f"JavaSDKMCPClient_{tool.get('name', 'unknown')}",
                    "description": tool.get('description', ''),
                    "parameters": tool.get('inputSchema', {})
                }
            }
            tool_callbacks.append(callback)
        
        return tool_callbacks
    
    async def execute_tool(self, tool_name: str, parameters: Dict[str, Any]) -> Dict[str, Any]:
        """执行工具调用"""
        # 移除前缀获取真实工具名
        real_tool_name = tool_name.replace("JavaSDKMCPClient_", "")
        return await self.mcp_client.call_tool(real_tool_name, parameters)