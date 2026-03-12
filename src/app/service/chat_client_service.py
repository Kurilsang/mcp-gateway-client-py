"""
聊天客户端服务实现
"""
import json
import logging
from typing import Dict, Any, Optional
from src.api.proxy_api import IChatClient, IMcpClient
from src.app.config.client_config import ClientConfig
from src.app.config.settings import app_config
from src.app.service.mcp_client_service import McpToolCallbackProvider

logger = logging.getLogger(__name__)


class ChatClientService(IChatClient):
    """聊天客户端服务实现，模拟Spring AI的ChatClient功能"""
    
    def __init__(self, 
                 base_url: Optional[str] = None,
                 model: Optional[str] = None,
                 mcp_client: Optional[IMcpClient] = None):
        self.base_url = base_url or f"http://127.0.0.1:{app_config.PROXY_PORT}"
        self.model = model or app_config.DEFAULT_MODEL
        self.mcp_client = mcp_client
        self.tool_provider = McpToolCallbackProvider(mcp_client) if mcp_client else None
        self.client = ClientConfig.create_http_client()
    
    async def prompt(self, message: str) -> Dict[str, Any]:
        """发送提示消息并获取响应"""
        try:
            # 构建请求数据
            request_data = {
                "messages": [
                    {"role": "user", "content": message}
                ],
                "model": self.model,
                **ClientConfig.get_default_chat_options()
            }
            
            # 如果有MCP工具，添加工具配置
            if self.tool_provider:
                tools = await self.tool_provider.get_tool_callbacks()
                if tools:
                    request_data["tools"] = tools
            
            # 发送请求到代理服务
            response = await self.client.post(
                f"{self.base_url}/v1/chat/completions",
                json=request_data,
                headers={"Content-Type": "application/json"}
            )
            response.raise_for_status()
            
            result = response.json()
            
            # 处理工具调用
            if "choices" in result and len(result["choices"]) > 0:
                choice = result["choices"][0]
                message_obj = choice.get("message", {})
                
                # 检查是否有工具调用
                tool_calls = message_obj.get("tool_calls", [])
                if tool_calls and self.tool_provider:
                    # 执行工具调用
                    for tool_call in tool_calls:
                        function = tool_call.get("function", {})
                        tool_name = function.get("name", "")
                        arguments = json.loads(function.get("arguments", "{}"))
                        
                        logger.info(f"执行工具调用: {tool_name}, 参数: {arguments}")
                        
                        try:
                            tool_result = await self.tool_provider.execute_tool(tool_name, arguments)
                            logger.info(f"工具执行结果: {tool_result}")
                        except Exception as e:
                            logger.error(f"工具执行失败: {e}")
            
            return result
            
        except Exception as e:
            logger.error(f"发送消息失败: {e}")
            raise
    
    async def call(self, message: str) -> str:
        """简化的调用方法，直接返回内容"""
        result = await self.prompt(message)
        
        if "choices" in result and len(result["choices"]) > 0:
            choice = result["choices"][0]
            message_obj = choice.get("message", {})
            return message_obj.get("content", "")
        
        return ""
    
    async def close(self):
        """关闭客户端连接"""
        await self.client.aclose()
        if self.mcp_client:
            await self.mcp_client.close()