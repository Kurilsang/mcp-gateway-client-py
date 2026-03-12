"""
代理控制器 - 对应Java的OpenAiApiProxyController
"""
import json
import logging
from fastapi import Request
from src.app.service.openai_proxy_service import OpenAiApiProxyService

logger = logging.getLogger(__name__)


class OpenAiApiProxyController:
    """OpenAI API代理控制器"""
    
    def __init__(self):
        self.openai_proxy = OpenAiApiProxyService()
    
    async def completions(self, request: Request):
        """
        代理AI接口调用
        curl -X POST http://127.0.0.1:8771/v1/chat/completions \
             -H "Content-Type: application/json" \
             -d '{"messages":[{"role":"user","content":"有哪些工具可以使用"}],"model":"gpt-4.1-mini"}'
        """
        try:
            # 获取请求体
            request_data = await request.json()
            
            # 记录请求入参
            logger.info(f"请求入参: {json.dumps(request_data, ensure_ascii=False, indent=2)}")
            
            # 调用AI接口
            response_data = await self.openai_proxy.completions(request_data)
            
            # 记录响应数据
            logger.info(f"响应数据: {json.dumps(response_data, ensure_ascii=False, indent=2)}")
            
            return response_data
            
        except Exception as e:
            logger.error(f"处理请求失败: {e}")
            return {"error": str(e)}
    
    async def health_check(self):
        """健康检查接口"""
        return {"status": "ok", "service": "MCP Gateway Client Proxy"}
    
    async def root(self):
        """根路径"""
        return {
            "message": "MCP Gateway Client Proxy",
            "version": "1.0.0",
            "endpoints": {
                "completions": "/v1/chat/completions",
                "health": "/health"
            }
        }
    
    async def close(self):
        """关闭资源"""
        await self.openai_proxy.close()