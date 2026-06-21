import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_tools():
    # 1. 配置服务器参数
    server_params = StdioServerParameters(
        command="/Users/zzm/Desktop/my-first-mcp-tool/venv/bin/python3",
        args=["/Users/zzm/Desktop/my-first-mcp-tool/server.py"]
    )
    
    print("🚀 正在连接MCP服务器...")
    
    # 2. 建立连接
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            
            # 3. 初始化（必须的第一步）
            print("📋 正在初始化...")
            await session.initialize()
            print("✅ 初始化成功！")
            
            # 4. 列出可用工具
            print("\n📌 可用工具列表:")
            tools = await session.list_tools()
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")
            
            # 5. 测试get_current_time
            print("\n⏰ 测试 get_current_time:")
            try:
                result = await session.call_tool(
                    "get_current_time",
                    {"timezone": "Asia/Shanghai"}
                )
                print(f"  结果: {result.content[0].text}")
            except Exception as e:
                print(f"  ❌ 错误: {e}")
            
            # 6. 测试calculate
            print("\n🧮 测试 calculate:")
            try:
                result = await session.call_tool(
                    "calculate",
                    {"expression": "123 + 456 * 2"}
                )
                print(f"  结果: {result.content[0].text}")
            except Exception as e:
                print(f"  ❌ 错误: {e}")
            
            # 7. 再测试一个复杂计算
            print("\n📐 测试复杂计算:")
            try:
                result = await session.call_tool(
                    "calculate",
                    {"expression": "(10 + 20) * 3"}
                )
                print(f"  结果: {result.content[0].text}")
            except Exception as e:
                print(f"  ❌ 错误: {e}")

if __name__ == "__main__":
    asyncio.run(test_tools())