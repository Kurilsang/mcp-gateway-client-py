"""
应用主入口 - 对应Java的Application.java
"""
import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from src.app.config.settings import app_config
from src.trigger.http.proxy_controller import OpenAiApiProxyController

# 配置日志
logging.basicConfig(
    level=getattr(logging, app_config.LOG_LEVEL.upper()),
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# 创建FastAPI应用
app = FastAPI(title="MCP Gateway Client Proxy", version="1.0.0")

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 创建控制器实例
proxy_controller = OpenAiApiProxyController()


@app.post("/v1/chat/completions")
async def completions(request: Request):
    """代理AI接口调用"""
    return await proxy_controller.completions(request)


@app.get("/health")
async def health_check():
    """健康检查接口"""
    return await proxy_controller.health_check()


@app.get("/")
async def root():
    """根路径"""
    return await proxy_controller.root()


@app.on_event("shutdown")
async def shutdown_event():
    """应用关闭时的清理工作"""
    await proxy_controller.close()


if __name__ == "__main__":
    import uvicorn
    
    # 验证配置
    if not app_config.validate():
        exit(1)
    
    # 打印配置信息
    app_config.print_config()
    
    # 启动服务
    logger.info(f"启动MCP Gateway Client Proxy服务，端口: {app_config.PROXY_PORT}")
    uvicorn.run(app, host="0.0.0.0", port=app_config.PROXY_PORT)