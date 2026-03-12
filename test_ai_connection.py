#!/usr/bin/env python3
"""
测试AI服务连接
"""
import asyncio
import httpx
import json
import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.app.config.settings import app_config

async def test_ai_direct():
    """直接测试AI服务连接"""
    print("=== 直接测试AI服务连接 ===")
    print(f"AI服务地址: {app_config.AI_BASE_URL}")
    print(f"API Key: {app_config.AI_API_KEY[:20]}...")
    print(f"默认模型: {app_config.DEFAULT_MODEL}")
    
    # 构建请求数据
    request_data = {
        "model": app_config.DEFAULT_MODEL,
        "messages": [
            {"role": "user", "content": "Say this is a test!"}
        ],
        "temperature": 0.7
    }
    
    print(f"\n请求数据: {json.dumps(request_data, indent=2)}")
    
    # 创建HTTP客户端
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(
                f"{app_config.AI_BASE_URL}/v1/chat/completions",
                json=request_data,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {app_config.AI_API_KEY}"
                }
            )
            
            print(f"\n响应状态码: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"响应数据: {json.dumps(result, indent=2, ensure_ascii=False)}")
                
                # 提取回复内容
                if "choices" in result and len(result["choices"]) > 0:
                    content = result["choices"][0]["message"]["content"]
                    print(f"\n✓ AI回复: {content}")
                    print("✓ AI服务连接成功！")
                else:
                    print("✗ 响应格式异常")
            else:
                print(f"✗ 请求失败: {response.status_code}")
                print(f"错误信息: {response.text}")
                
        except Exception as e:
            print(f"✗ 连接失败: {e}")

async def test_proxy_service():
    """测试通过代理服务连接"""
    print("\n=== 测试通过代理服务连接 ===")
    
    proxy_url = f"http://127.0.0.1:{app_config.PROXY_PORT}"
    print(f"代理服务地址: {proxy_url}")
    
    # 构建请求数据
    request_data = {
        "model": app_config.DEFAULT_MODEL,
        "messages": [
            {"role": "user", "content": "Hello, this is a proxy test!"}
        ],
        "temperature": 0.7
    }
    
    print(f"请求数据: {json.dumps(request_data, indent=2)}")
    
    # 创建HTTP客户端
    async with httpx.AsyncClient(timeout=30.0) as client:
        try:
            response = await client.post(
                f"{proxy_url}/v1/chat/completions",
                json=request_data,
                headers={"Content-Type": "application/json"}
            )
            
            print(f"\n响应状态码: {response.status_code}")
            
            if response.status_code == 200:
                result = response.json()
                print(f"响应数据: {json.dumps(result, indent=2, ensure_ascii=False)}")
                
                # 提取回复内容
                if "choices" in result and len(result["choices"]) > 0:
                    content = result["choices"][0]["message"]["content"]
                    print(f"\n✓ AI回复: {content}")
                    print("✓ 代理服务连接成功！")
                else:
                    print("✗ 响应格式异常")
            else:
                print(f"✗ 请求失败: {response.status_code}")
                print(f"错误信息: {response.text}")
                
        except httpx.ConnectError:
            print("✗ 代理服务未启动，请先运行: python run.py")
        except Exception as e:
            print(f"✗ 连接失败: {e}")

async def main():
    """主函数"""
    print("AI服务连接测试工具")
    print("==================")
    
    # 验证配置
    if not app_config.validate():
        print("配置验证失败，请检查配置")
        return
    
    print("\n选择测试模式:")
    print("1. 直接测试AI服务")
    print("2. 测试代理服务（需要先启动代理）")
    print("3. 两个都测试")
    
    choice = input("\n请输入选择 (1-3): ").strip()
    
    if choice == "1":
        await test_ai_direct()
    elif choice == "2":
        await test_proxy_service()
    elif choice == "3":
        await test_ai_direct()
        await test_proxy_service()
    else:
        print("无效选择")

if __name__ == "__main__":
    asyncio.run(main())