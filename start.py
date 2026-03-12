#!/usr/bin/env python3
"""
MCP Gateway Client Proxy 启动脚本
"""

import sys
import subprocess
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

def check_dependencies():
    """检查依赖是否安装"""
    try:
        import fastapi
        import uvicorn
        import httpx
        import pydantic
        print("✓ 所有依赖已安装")
        return True
    except ImportError as e:
        print(f"✗ 缺少依赖: {e}")
        print("请运行: pip install -r requirements.txt")
        return False

def main():
    """主函数"""
    print("=== MCP Gateway Client Proxy 启动器 ===")
    
    # 检查依赖
    if not check_dependencies():
        sys.exit(1)
    
    # 检查配置
    from src.app.config.settings import app_config
    if not app_config.validate():
        print("配置验证失败，请检查配置")
        sys.exit(1)
    
    print("\n选择启动模式:")
    print("1. 启动代理服务")
    print("2. 运行测试客户端")
    print("3. 查看配置信息")
    
    choice = input("\n请输入选择 (1-3): ").strip()
    
    if choice == "1":
        print("\n启动代理服务...")
        os.system("python -m src.main")
    elif choice == "2":
        print("\n运行测试客户端...")
        os.system("python tests/test_api.py")
    elif choice == "3":
        print("\n当前配置信息:")
        app_config.print_config()
    else:
        print("无效选择")
        sys.exit(1)

if __name__ == "__main__":
    main()