import asyncio
import sys
from contextlib import AsyncExitStack
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


class MCPDebugClient:
    def __init__(self):
        self.session: ClientSession | None = None
        self.exit_stack = AsyncExitStack()

    async def connect(self, server_script_path: str):
        path = Path(server_script_path).resolve()

        server_params = StdioServerParameters(
            command="uv",
            args=["--directory", str(path.parent), "run", path.name],
            env=None,
        )

        stdio_transport = await self.exit_stack.enter_async_context(
            stdio_client(server_params)
        )
        stdio, write = stdio_transport

        self.session = await self.exit_stack.enter_async_context(
            ClientSession(stdio, write)
        )

        await self.session.initialize()

        response = await self.session.list_tools()
        tools = response.tools
        print("\nConnected to server.")
        print("Available tools:", [tool.name for tool in tools])

    async def interactive_loop(self):
        print("\nType tool name and JSON args.")
        print("Example:")
        print('  get_latest_news {}')
        print('  get_usd_rate {"currency": "EUR"}')
        print("Type 'quit' to exit.\n")

        while True:
            raw = input(">>> ").strip()
            if raw == "quit":
                break

            try:
                name, args = raw.split(" ", 1)
                import json
                args_dict = json.loads(args)

                result = await self.session.call_tool(name, args_dict)
                print("\nResult:\n")
                print(result.content)

            except Exception as e:
                print("Error:", e)

    async def cleanup(self):
        await self.exit_stack.aclose()


async def main():
    if len(sys.argv) < 2:
        print("Usage: python debug_client.py <path_to_server_script>")
        return

    client = MCPDebugClient()
    try:
        await client.connect(sys.argv[1])
        await client.interactive_loop()
    finally:
        await client.cleanup()


if __name__ == "__main__":
    asyncio.run(main())
