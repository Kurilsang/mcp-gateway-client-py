#!/usr/bin/env python3
"""
快速启动脚本
"""
import os
import sys

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

if __name__ == "__main__":
    from src.main import app
    import uvicorn
    from src.app.config.settings import app_config
    
    # 验证配置
    if not app_config.validate():
        print("配置验证失败，请检查配置")
        sys.exit(1)
    
    # 打印配置信息
    app_config.print_config()
    
    # 启动服务
    print(f"启动MCP Gateway Client Proxy服务，端口: {app_config.PROXY_PORT}")
    uvicorn.run(app, host="0.0.0.0", port=app_config.PROXY_PORT)