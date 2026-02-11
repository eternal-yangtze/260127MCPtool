import argparse
import json
from mcp.server.fastmcp import FastMCP

from weather_tool import register_weather_tool, parse_weather,fetch_weather
from usd_tool import register_usd_tool, fetch_usd
from news_tool import register_news_tool, fetch_latest_news

import os
print("HTTP_PROXY =", os.getenv("HTTP_PROXY"))
print("HTTPS_PROXY =", os.getenv("HTTPS_PROXY"))

# -----------------------------
# MCP Server
# -----------------------------
mcp = FastMCP("weather")


# 注册所有 tool
# mcp 查询实时温度
register_weather_tool(mcp)
# mcp 汇率转化
register_usd_tool(mcp)
# mcp 查询google news
register_news_tool(mcp)



# -----------------------------
# CLI Test（运行注意事项：关闭梯子，不设置set HTTP_PROXY和https的）
# # 测试路径：不打开梯子，也不用set proxy
# uv run main.py weather --lat 39.9 --lon 116.3 ## 查询北京市气温
# -----------------------------
async def cli_test_weather(lat: float, lon: float, dump: bool):
    # 复用 MCP tool 本身其实也可以
    # TODO: 拆解出命令行测试的功能
    data = await fetch_weather(lat, lon)

    print("=== RAW JSON ===")
    if dump:
        print(json.dumps(data, indent=2, ensure_ascii=False))
    else:
        print("(use --dump to print full JSON)")

    print("\n=== PARSED RESULT ===")
    print(parse_weather(data))

# 测试路径：不打开梯子，也不用set proxy
# uv run main.py usd --currency 人民币
async def cli_test_usd(currency: str, dump: bool):
    # 复用 MCP tool 本身其实也可以
    # TODO: 拆解出命令行测试的功能
    data = await fetch_usd(currency) # data应该是json

    # print("=== RAW JSON ===")
    # if dump:
    #     print(json.dumps(data, indent=2, ensure_ascii=False))
    # else:
    #     print("(use --dump to print full JSON)")

    # print("\n=== PARSED RESULT ===") # no need to parse here
    print(data)

# 测试路径：
# 打开梯子，并且设置命令行
# D:\myProjects\python_projects\260127MCPtool\serverForClaude>set HTTP_PROXY=http://127.0.0.1:7890
# D:\myProjects\python_projects\260127MCPtool\serverForClaude>set HTTPS_PROXY=http://127.0.0.1:7890
# D:\myProjects\python_projects\260127MCPtool\serverForClaude>uv run main.py news --dump
async def cli_test_news(news: str, dump: bool):
    # TODO :make a cli test for news api
    print("TODO: make a cli test")
    news = await fetch_latest_news()
    print(news)


# -----------------------------
# Entry point
# -----------------------------
def main():
    parser = argparse.ArgumentParser(description="MCP Weather Server")
    subparsers  = parser.add_subparsers(dest="command")
    
    # -------- weather subcommand --------
    weather_parser = subparsers.add_parser("weather", help="Weather query")
    weather_parser.add_argument("--lat", type=float, required=True)
    weather_parser.add_argument("--lon", type=float, required=True)
    weather_parser.add_argument("--dump", action="store_true")

    # -------- usd subcommand --------
    usd_parser = subparsers.add_parser("usd", help="USD exchange rate")
    usd_parser.add_argument("--currency", type=str, required=True)
    usd_parser.add_argument("--dump", action="store_true")

    # -------- news subcommand --------
    news_parser = subparsers.add_parser("news", help="News query")
    news_parser.add_argument("--news", type=str, required=False)
    news_parser.add_argument("--dump", action="store_true")

    args = parser.parse_args()
    import asyncio
    if args.command == "weather":
        asyncio.run(cli_test_weather(args.lat, args.lon, args.dump))
    elif args.command == "usd":
        print("TODO: usd cli test")
        asyncio.run(cli_test_usd(args.currency, args.dump))
    elif args.command == "news":
        asyncio.run(cli_test_news(args.news, args.dump))
    else:
        mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
