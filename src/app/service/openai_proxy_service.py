"""
OpenAI代理服务实现 - 对应Java的proxy-trigger层
"""
import logging
from typing import Dict, Any
from src.api.proxy_api import IOpenAiApiProxy
from src.app.config.client_config import ClientConfig
from src.app.config.settings import app_config

logger = logging.getLogger(__name__)


class OpenAiApiProxyService(IOpenAiApiProxy):
    """OpenAI API代理服务实现"""
    
    def __init__(self):
        self.client = ClientConfig.create_openai_client()
    
    async def completions(self, request_data: Dict[str, Any]) -> Dict[str, Any]:
        """调用AI接口"""
        try:
            response = await self.client.post(
                f"{app_config.AI_BASE_URL}/v1/chat/completions",
                json=request_data
            )
            response.raise_for_status()
            return response.json()
        except Exception as e:
            logger.error(f"调用AI接口失败: {e}")
            raise
    
    async def close(self):
        """关闭客户端连接"""
        await self.client.aclose()