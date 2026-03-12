"""
API测试 - 对应Java的ApiTest
"""
import asyncio
import logging
import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from src.app.service.chat_client_service import ChatClientService
from src.app.service.mcp_client_service import McpClientService
from src.app.config.settings import app_config

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ApiTest:
    """API测试类"""
    
    def __init__(self):
        self.mcp_client = None
        self.chat_client = None
    
    async def test_chat_with_mcp(self):
        """测试带MCP工具的聊天功能"""
        try:
            # 创建MCP客户端
            self.mcp_client = McpClientService("http://localhost:8701")
            
            # 创建聊天客户端
            self.chat_client = ChatClientService(
                base_url=f"http://127.0.0.1:{app_config.PROXY_PORT}",
                model="gpt-4o",
                mcp_client=self.mcp_client
            )
            
            # 初始化MCP连接
            init_result = await self.mcp_client.initialize()
            logger.info(f"Tool SSE MCP Initialized: {init_result}")
            
            # 测试聊天
            response = await self.chat_client.call("有哪些工具可以使用")
            logger.info(f"测试结果: {response}")
            
        except Exception as e:
            logger.error(f"测试失败: {e}")
        finally:
            await self.cleanup()
    
    async def test_simple_chat(self):
        """测试简单聊天功能（不使用MCP工具）"""
        try:
            # 创建聊天客户端
            self.chat_client = ChatClientService(
                base_url=f"http://127.0.0.1:{app_config.PROXY_PORT}",
                model="gpt-4o"
            )
            
            response = await self.chat_client.call("你好，请介绍一下你自己")
            logger.info(f"简单聊天响应: {response}")
            
        except Exception as e:
            logger.error(f"简单聊天测试失败: {e}")
        finally:
            await self.cleanup()
    
    async def test_mcp_tools(self):
        """测试MCP工具调用"""
        try:
            # 创建MCP客户端
            self.mcp_client = McpClientService("http://localhost:8701")
            
            # 初始化连接
            init_result = await self.mcp_client.initialize()
            logger.info(f"MCP初始化结果: {init_result}")
            
            # 获取工具列表
            tools = await self.mcp_client.get_tools()
            logger.info(f"可用工具: {tools}")
            
            # 如果有工具，尝试调用
            if tools:
                tool_name = tools[0].get('name', '')
                if tool_name:
                    # 构造测试参数
                    test_params = {
                        "xxxRequest01": {
                            "city": "beijing",
                            "company": {
                                "name": "alibaba",
                                "type": "tech"
                            }
                        },
                        "xxxRequest02": {
                            "employeeCount": "100"
                        }
                    }
                    
                    tool_result = await self.mcp_client.call_tool(tool_name, test_params)
                    logger.info(f"工具调用结果: {tool_result}")
            
        except Exception as e:
            logger.error(f"MCP工具测试失败: {e}")
        finally:
            await self.cleanup()
    
    async def cleanup(self):
        """清理资源"""
        if self.chat_client:
            await self.chat_client.close()
        if self.mcp_client:
            await self.mcp_client.close()


async def main():
    """主测试函数"""
    test = ApiTest()
    
    print("选择测试模式:")
    print("1. 测试带MCP工具的聊天")
    print("2. 测试简单聊天")
    print("3. 测试MCP工具调用")
    
    choice = input("请输入选择 (1-3): ").strip()
    
    if choice == "1":
        print("开始测试带MCP工具的聊天...")
        await test.test_chat_with_mcp()
    elif choice == "2":
        print("开始测试简单聊天...")
        await test.test_simple_chat()
    elif choice == "3":
        print("开始测试MCP工具调用...")
        await test.test_mcp_tools()
    else:
        print("无效选择，退出程序")


if __name__ == "__main__":
    asyncio.run(main())