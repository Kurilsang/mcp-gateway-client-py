#!/usr/bin/env python3
"""
完整工作流测试 - 测试AI通过代理调用MCP工具
"""
import asyncio
import logging
import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app.service.chat_client_service import ChatClientService
from src.app.service.mcp_client_service import McpClientService
from src.app.config.settings import app_config

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


async def test_ai_call_mcp_tool():
    """测试AI调用MCP工具的完整流程"""
    
    mcp_client = None
    chat_client = None
    
    try:
        # 创建MCP客户端
        mcp_client = McpClientService("http://localhost:8701")
        
        # 创建聊天客户端
        chat_client = ChatClientService(
            base_url=f"http://127.0.0.1:{app_config.PROXY_PORT}",
            model="gpt-4o",
            mcp_client=mcp_client
        )
        
        # 初始化MCP连接
        init_result = await mcp_client.initialize()
        logger.info(f"MCP初始化结果: {init_result}")
        
        print("=== 测试AI调用MCP工具 ===")
        
        # 测试1: 询问可用工具
        print("\n1. 询问可用工具:")
        response1 = await chat_client.call("有哪些工具可以使用？")
        print(f"AI回复: {response1}")
        
        # 测试2: 让AI调用获取当前时间的工具
        print("\n2. 让AI获取当前时间:")
        response2 = await chat_client.call("请帮我获取当前系统时间")
        print(f"AI回复: {response2}")
        
        # 测试3: 让AI调用获取公司员工信息的工具
        print("\n3. 让AI获取阿里巴巴在北京的员工信息:")
        response3 = await chat_client.call("请帮我查询阿里巴巴公司在北京的员工信息，员工姓名是张三")
        print(f"AI回复: {response3}")
        
        # 测试4: 让AI获取城市公司列表
        print("\n4. 让AI获取上海的公司列表:")
        response4 = await chat_client.call("请帮我查询上海有哪些主要公司")
        print(f"AI回复: {response4}")
        
        print("\n=== 测试完成 ===")
        
    except Exception as e:
        logger.error(f"测试失败: {e}")
    finally:
        # 清理资源
        if chat_client:
            await chat_client.close()
        if mcp_client:
            await mcp_client.close()


if __name__ == "__main__":
    print("开始完整工作流测试...")
    asyncio.run(test_ai_call_mcp_tool())