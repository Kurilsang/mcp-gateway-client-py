# MCP Gateway Client Proxy (Python版本)

这是一个用Python实现的MCP客户端代理，用于在AI接口和MCP服务端之间做代理，方便调试和查看MCP协议的通信数据。

## 功能特性

- **AI接口代理**: 代理OpenAI兼容的聊天接口
- **MCP协议支持**: 与MCP服务端进行通信
- **请求日志**: 详细记录请求和响应数据，便于调试
- **工具调用**: 支持MCP工具的自动发现和调用
- **异步处理**: 基于FastAPI和httpx的异步架构
- **分层架构**: 参考Java项目的分层设计，代码结构清晰

## 项目结构

```
mcp-gateway-client-py/
├── src/                           # 源代码目录
│   ├── api/                       # API接口定义层 (对应Java的proxy-api)
│   │   └── proxy_api.py          # 接口定义
│   ├── app/                       # 应用层 (对应Java的proxy-app)
│   │   ├── config/               # 配置层
│   │   │   ├── settings.py       # 应用配置
│   │   │   └── client_config.py  # 客户端配置
│   │   └── service/              # 服务层
│   │       ├── openai_proxy_service.py    # OpenAI代理服务
│   │       ├── mcp_client_service.py      # MCP客户端服务
│   │       └── chat_client_service.py     # 聊天客户端服务
│   ├── trigger/                   # 触发层 (对应Java的proxy-trigger)
│   │   └── http/                 # HTTP控制器
│   │       └── proxy_controller.py       # 代理控制器
│   └── main.py                   # 应用主入口
├── tests/                        # 测试目录
│   └── test_api.py              # API测试 (对应Java的ApiTest)
├── test_ai_connection.py        # AI服务连接测试工具
├── requirements.txt              # 依赖包列表
├── start.py                     # 启动脚本
├── .env.example                 # 环境变量示例
└── README.md                    # 项目说明
```

## 分层架构说明

### API层 (`src/api/`)
- **proxy_api.py**: 定义所有接口的抽象基类，类似Java的接口定义

### 应用层 (`src/app/`)
- **config/**: 配置管理
  - `settings.py`: 应用配置类，管理所有配置项
  - `client_config.py`: 客户端配置，提供客户端实例化方法
- **service/**: 服务实现层
  - `openai_proxy_service.py`: OpenAI API代理服务实现
  - `mcp_client_service.py`: MCP客户端服务实现
  - `chat_client_service.py`: 聊天客户端服务实现

### 触发层 (`src/trigger/`)
- **http/**: HTTP接口层
  - `proxy_controller.py`: 代理控制器，处理HTTP请求

### 主入口 (`src/main.py`)
- 应用启动入口，配置FastAPI应用和路由

## 安装和运行

### 1. 安装依赖

```bash
cd mcp-gateway-client-py
pip install -r requirements.txt
```

### 2. 配置环境变量（可选）

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑配置文件
# AI服务配置
export AI_BASE_URL="https://yunwu.ai"
export AI_API_KEY="sk-mWDhedqMplSqa0tE5ufbWwaLff0XV9h4j5AU0PE05skrQmXV"

# MCP服务配置
export MCP_BASE_URL="http://localhost:8701"

# 代理服务配置
export PROXY_PORT="8771"
```

### 3. 启动服务

```bash
# 使用启动脚本（推荐）
python start.py

# 或直接启动主程序
python -m src.main
```

### 4. 测试连接

```bash
# 测试AI服务连接
python test_ai_connection.py

# 运行完整测试
python tests/test_api.py
```

## API接口

### 聊天接口

```bash
curl -X POST http://127.0.0.1:8771/v1/chat/completions \
     -H "Content-Type: application/json" \
     -d '{
       "messages": [
         {"role": "user", "content": "有哪些工具可以使用"}
       ],
       "model": "gpt-4o"
     }'
```

### 健康检查

```bash
curl http://127.0.0.1:8771/health
```

## 与Java版本的对应关系

| Java组件 | Python组件 | 说明 |
|---------|-----------|------|
| `proxy-api` | `src/api/` | 接口定义层 |
| `proxy-app` | `src/app/` | 应用层，包含配置和服务 |
| `proxy-trigger` | `src/trigger/` | 触发层，HTTP接口处理 |
| `IOpenAiApiProxy` | `IOpenAiApiProxy` | AI接口代理抽象 |
| `OpenAiApiProxyController` | `OpenAiApiProxyController` | HTTP控制器 |
| `ChatClient.Builder` | `ChatClientService` | 聊天客户端 |
| `McpSyncClient` | `McpClientService` | MCP客户端 |
| `SyncMcpToolCallbackProvider` | `McpToolCallbackProvider` | 工具回调提供者 |
| `ApiTest` | `tests/test_api.py` | API测试类 |

## 使用流程

1. **启动MCP服务**: 确保MCP服务端已经启动（默认端口8701）
2. **启动代理服务**: 运行 `python start.py` 选择启动代理服务
3. **发送请求**: 向代理服务发送聊天请求
4. **查看日志**: 在控制台查看详细的请求和响应日志

## 测试工具

### AI连接测试工具

使用 `test_ai_connection.py` 可以快速测试AI服务的连接状态：

```bash
python test_ai_connection.py
```

该工具提供三种测试模式：
1. **直接测试AI服务**: 直接向AI服务发送请求，验证API配置
2. **测试代理服务**: 通过代理服务测试完整链路
3. **两个都测试**: 同时进行上述两种测试

### 完整功能测试

使用 `tests/test_api.py` 进行完整的功能测试：

```bash
python tests/test_api.py
```

## 配置说明

### 环境变量支持

所有配置项都支持通过环境变量设置：

- `PROXY_PORT`: 代理服务端口（默认8771）
- `AI_BASE_URL`: AI服务地址
- `AI_API_KEY`: AI服务API密钥
- `MCP_BASE_URL`: MCP服务地址（默认localhost:8701）
- `DEFAULT_MODEL`: 默认AI模型
- `REQUEST_TIMEOUT`: 请求超时时间（秒）
- `LOG_LEVEL`: 日志级别

## 调试功能

### 请求日志

代理会详细记录所有请求和响应数据，便于调试MCP协议：

```json
{
  "messages": [
    {"content": "有哪些工具可以使用", "role": "user"}
  ],
  "model": "gpt-4.1-mini",
  "stream": false,
  "temperature": 0.7,
  "tools": [
    {
      "type": "function",
      "function": {
        "description": "获取公司雇员信息",
        "name": "JavaSDKMCPClient_getCompanyEmployee",
        "parameters": {
          "type": "object",
          "properties": {
            "xxxRequest01": {
              "type": "object",
              "properties": {
                "city": {"type": "string", "description": "城市名称"},
                "company": {
                  "type": "object",
                  "properties": {
                    "name": {"type": "string", "description": "公司名称"},
                    "type": {"type": "string", "description": "公司类型"}
                  }
                }
              }
            }
          }
        }
      }
    }
  ]
}
```

## 注意事项

1. **MCP服务依赖**: 使用MCP功能前需要确保MCP服务端正常运行
2. **API密钥**: 请替换配置中的API密钥为有效密钥
3. **网络连接**: 确保能够访问AI服务和MCP服务
4. **Python路径**: 使用模块化导入，确保Python路径正确

## 扩展功能

- 支持更多AI模型
- 添加请求缓存
- 实现请求限流
- 添加监控指标
- 支持配置文件
- 添加单元测试