# MCP Weather & News Tools

我的第一个程序员项目 - 基于 MCP (Model Context Protocol) 的实用工具集合

## 📖 项目简介

这是一个轻量级的 MCP 服务器项目,为 Claude Desktop 提供三个实用工具:

- 🌡️ **天气查询** - 获取任意经纬度的实时天气信息
- 💱 **汇率转换** - 查询 USD 兑换各国货币的实时汇率
- 📰 **新闻获取** - 获取最近 24 小时的国际新闻 (来源: Associated Press)

## 🎯 项目意义

### 技术价值

**1. LLM 工具调用的实践范式**
- 展示了如何为大语言模型提供实时数据访问能力
- 实现了 AI 与外部 API 的标准化集成模式
- 验证了 MCP 协议在实际场景中的可行性

**2. 跨环境兼容性设计**
- 支持三种独立的测试环境 (CLI / Debug Client / Claude Desktop)
- 解决了代理环境下的网络访问问题
- 实现了工具的可插拔架构,便于扩展和维护

**3. 多语言与多格式处理**
- 智能识别中英文货币输入,降低用户使用门槛
- 处理不同 API 的响应格式 (JSON / RSS / XML)
- 实现了容错机制和降级策略

### 应用价值

**1. 增强 AI 的实时信息能力**
- 突破 LLM 知识截止日期的限制
- 为 Claude 提供准确的实时数据源
- 减少 AI 幻觉和过时信息的风险

**2. 可复用的工具开发模板**
- 提供了标准的 MCP 工具开发框架
- 展示了从 API 集成到工具注册的完整流程
- 可作为开发其他 MCP 工具的参考实现

**3. 实际使用场景**
- 旅行规划中的天气查询
- 跨境交易中的汇率计算
- 信息获取中的新闻摘要
- 可组合使用实现更复杂的工作流

### 架构价值

**1. 模块化设计**
- 每个工具独立实现,互不干扰
- 统一的注册接口,易于添加新工具
- 清晰的职责分离 (API 层 / 工具层 / 服务层)

**2. 可测试性**
- 提供独立的 CLI 测试能力
- 实现了 Debug Client 用于开发调试
- 支持生产环境的集成测试

**3. 可扩展性**
- 基于 FastMCP 框架,易于添加新功能
- API 层抽象,便于替换数据源
- 支持多种传输协议 (当前为 stdio)

## ✨ 功能特性

### 1. 天气工具 (Weather Tool)
- 基于 Open-Meteo API
- 支持全球任意坐标查询
- 返回温度、风速、风向等信息

### 2. 汇率工具 (USD Exchange Rate Tool)
- 基于 Frankfurter API
- 支持 30+ 种货币
- 智能识别中英文货币名称 (如: "人民币"、"CNY"、"yuan")

### 3. 新闻工具 (News Tool)
- 获取 Google News RSS 订阅源
- 专注于美联社 (Associated Press) 的国际新闻
- 过去 24 小时内的最新资讯

## 🚀 快速开始

### 环境要求

- Python 3.10+
- uv (Python package manager)
- Claude Desktop (可选,用于 GUI 测试)

### 安装步骤

1. **克隆项目**
```bash
git clone <your-repo-url>
cd <project-directory>
```

2. **安装依赖**
```bash
uv sync
```

## 🧪 测试方法

本项目提供三种测试方式:

### 方法 1: CLI 命令行测试

#### 测试天气工具
```bash
# 查询北京天气
uv run main.py weather --lat 39.9 --lon 116.3

# 查看完整 JSON 响应
uv run main.py weather --lat 39.9 --lon 116.3 --dump
```

#### 测试汇率工具
```bash
# 查询人民币汇率
uv run main.py usd --currency 人民币

# 查询欧元汇率
uv run main.py usd --currency EUR
```

#### 测试新闻工具
```bash
# ⚠️ 不需要先配置代理。如果之前没有`transport=transport`锁死代理路径的处理，那还是要set proxy的：
set HTTP_PROXY=http://127.0.0.1:7890
set HTTPS_PROXY=http://127.0.0.1:7890

uv run main.py news --dump
```

### 方法 2: 伪客户端测试 (client.py)

使用内置的调试客户端进行交互式测试:

```bash
uv run client.py main.py
```

进入交互模式后:
```
>>> get_current_weather {"latitude": 39.9, "longitude": 116.3}
>>> get_usd_rate {"currency": "人民币"}
>>> get_latest_news {}
>>> quit
```

### 方法 3: Claude Desktop 集成

1. **配置 Claude Desktop**

编辑配置文件:
- Windows: `%APPDATA%\Claude\claude_desktop_config.json`
- macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
- 本机是：`C:\Users\Administrator\AppData\Roaming\Claude\claude_desktop_config.json`
添加以下配置:
```json
{
  "mcpServers": {
    "weather": {
      "command": "uv",
      "args": [
        "run",
        "--project",
        "D:/myProjects/python_projects/260127MCPtool/serverForClaude",
        "python",
        "D:/myProjects/python_projects/260127MCPtool/serverForClaude/main.py"
      ],
      "env": {
        "HTTP_PROXY": "http://127.0.0.1:7890",
        "HTTPS_PROXY": "http://127.0.0.1:7890"
      }
    }
  },
  "preferences": {
    "legacyQuickEntryEnabled": false,
    "coworkScheduledTasksEnabled": false,
    "sidebarMode": "chat"
  }
}
```

2. **重启 Claude Desktop**

3. **在对话中使用工具**
```
你: 帮我查一下北京的天气
你: 今天美元兑人民币的汇率是多少?
你: 有什么国际新闻吗?
```

## 📁 项目结构

> 说明：这个是当前的D:\myProjects\python_projects\260127MCPtool\serverForClaude下的主干结构

```
.
├── main.py              # 主程序入口,MCP 服务器
├── weather_tool.py      # 天气查询工具
├── usd_tool.py          # 汇率转换工具
├── news_tool.py         # 新闻获取工具
├── client.py            # 调试客户端
└── README.md            # 项目文档
```

## ⚙️ 重要说明

### 代理配置（假如weather_tool和usd_tool的trust_env=true，那么：cli应该：）

- **天气工具** 和 **汇率工具**: 不使用梯子和代理
- **新闻工具**: 打开梯子并需要配置代理访问 Google News

```bash
# Windows
set HTTP_PROXY=http://127.0.0.1:7890
set HTTPS_PROXY=http://127.0.0.1:7890

# Linux/macOS
export HTTP_PROXY=http://127.0.0.1:7890
export HTTPS_PROXY=http://127.0.0.1:7890
```

### 货币代码支持

汇率工具支持多种输入方式:
- 标准代码: `CNY`, `EUR`, `JPY`, `GBP`
- 中文名称: `人民币`, `欧元`, `日元`, `英镑`
- 英文名称: `yuan`, `euro`, `yen`, `pound`

完整支持列表可通过 API 动态获取: https://api.frankfurter.app/currencies

## 🛠️ 技术栈

- **MCP Framework**: FastMCP
- **HTTP Client**: httpx
- **APIs**:
  - Open-Meteo (天气数据)
  - Frankfurter (汇率数据)
  - Google News RSS (新闻数据)

## 🐛 常见问题

### Q: 新闻工具无法访问?
A: 确保已配置 HTTP/HTTPS 代理,Google News 在某些地区需要代理访问。

### Q: 汇率工具不支持某个货币?
A: 运行以下命令查看支持的货币列表:
```bash
curl https://api.frankfurter.app/currencies
```

### Q: Claude Desktop 无法识别工具?
A: 检查配置文件路径是否正确,重启 Claude Desktop 后生效。

## 📝 开发笔记

这是我的第一个程序员项目,在开发过程中学到了:
- MCP 协议的基本原理
- 异步编程 (async/await)
- API 集成与错误处理
- 命令行工具开发
- 代理配置与网络调试

## 📄 许可证

MIT License

## 🙏 致谢

- Claude Desktop 团队提供的 MCP 框架
- Open-Meteo 提供的免费天气 API
- Frankfurter 提供的免费汇率 API
- Associated Press 的新闻源
- MCP社区https://modelcontextprotocol.io/community/contributing

---

**作者**: [eternal-yangtze]
**项目开始时间**: 2026
**状态**: 积极维护中，计划使用ts升级该项目 ✨