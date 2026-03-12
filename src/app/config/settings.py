"""
应用配置 - 对应Java的配置类
"""
import os
from typing import Optional


class AppConfig:
    """应用配置类，管理所有配置项"""
    
    # 服务端口
    PROXY_PORT: int = int(os.getenv("PROXY_PORT", "8771"))
    
    # AI服务配置
    AI_BASE_URL: str = os.getenv("AI_BASE_URL", "https://yunwu.ai")
    AI_API_KEY: str = os.getenv("AI_API_KEY", "sk-mWDhedqMplSqa0tE5ufbWwaLff0XV9h4j5AU0PE05skrQmXV")
    
    # MCP服务配置
    MCP_BASE_URL: str = os.getenv("MCP_BASE_URL", "http://localhost:8701")
    MCP_SSE_ENDPOINT: str = f"{MCP_BASE_URL}/sse"
    
    # 默认模型
    DEFAULT_MODEL: str = os.getenv("DEFAULT_MODEL", "gpt-4o")
    
    # 请求超时配置
    REQUEST_TIMEOUT: int = int(os.getenv("REQUEST_TIMEOUT", "60"))
    
    # 日志级别
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    
    @classmethod
    def validate(cls) -> bool:
        """验证配置是否有效"""
        required_fields = ["AI_BASE_URL", "AI_API_KEY"]
        
        for field in required_fields:
            value = getattr(cls, field, None)
            if not value or value == "":
                print(f"错误: 配置项 {field} 不能为空")
                return False
        
        return True
    
    @classmethod
    def print_config(cls):
        """打印当前配置"""
        print("=== 当前配置 ===")
        print(f"代理端口: {cls.PROXY_PORT}")
        print(f"AI服务地址: {cls.AI_BASE_URL}")
        print(f"AI API Key: {cls.AI_API_KEY[:10]}...")
        print(f"MCP服务地址: {cls.MCP_BASE_URL}")
        print(f"默认模型: {cls.DEFAULT_MODEL}")
        print(f"请求超时: {cls.REQUEST_TIMEOUT}秒")
        print(f"日志级别: {cls.LOG_LEVEL}")
        print("================")


# 全局配置实例
app_config = AppConfig()