"""
客户端配置 - 对应Java的ChatClientConfig
"""
import httpx
from src.api.proxy_api import IOpenAiApiProxy, IMcpClient, IChatClient
from src.app.config.settings import app_config


class ClientConfig:
    """客户端配置类"""
    
    @staticmethod
    def create_http_client() -> httpx.AsyncClient:
        """创建HTTP客户端"""
        return httpx.AsyncClient(
            timeout=httpx.Timeout(app_config.REQUEST_TIMEOUT),
            headers={
                "Content-Type": "application/json"
            }
        )
    
    @staticmethod
    def create_openai_client() -> httpx.AsyncClient:
        """创建OpenAI客户端"""
        return httpx.AsyncClient(
            timeout=httpx.Timeout(app_config.REQUEST_TIMEOUT),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {app_config.AI_API_KEY}"
            }
        )
    
    @staticmethod
    def get_default_chat_options() -> dict:
        """获取默认聊天选项"""
        return {
            "model": app_config.DEFAULT_MODEL,
            "stream": False,
            "temperature": 0.7
        }