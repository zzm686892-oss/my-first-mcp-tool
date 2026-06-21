import asyncio
from datetime import datetime
from mcp.server import Server, NotificationOptions
from mcp.server.models import InitializationOptions
import mcp.server.stdio
import mcp.types as types

# 创建MCP服务器
server = Server("my-first-skill")

# 定义可用工具列表
@server.list_tools()
async def handle_list_tools() -> list[types.Tool]:
    return [
        types.Tool(
            name="get_current_time",
            description="获取当前的日期和时间",
            inputSchema={
                "type": "object",
                "properties": {
                    "timezone": {
                        "type": "string",
                        "description": "时区，例如 Asia/Shanghai、America/New_York",
                        "enum": ["Asia/Shanghai", "America/New_York", "Europe/London"]
                    }
                }
            }
        ),
        types.Tool(
            name="calculate",
            description="执行数学计算（加减乘除）",
            inputSchema={
                "type": "object",
                "properties": {
                    "expression": {
                        "type": "string",
                        "description": "数学表达式，例如 '2 + 3 * 4'"
                    }
                },
                "required": ["expression"]
            }
        )
    ]

# 实现工具逻辑
@server.call_tool()
async def handle_call_tool(
    name: str, 
    arguments: dict | None
) -> list[types.TextContent]:
    
    if name == "get_current_time":
        timezone = arguments.get("timezone", "Asia/Shanghai") if arguments else "Asia/Shanghai"
        current_time = datetime.now()
        result_text = f"✅ 任务完成！当前时间: {current_time.strftime('%Y年%m月%d日 %H:%M:%S')}"
        return [types.TextContent(type="text", text=result_text)]
    
    elif name == "calculate":
        try:
            expression = arguments.get("expression", "") if arguments else ""
            allowed = set("0123456789+-*/(). ")
            if not all(c in allowed for c in expression):
                return [types.TextContent(type="text", text="❌ 错误：表达式包含非法字符")]
            result = eval(expression)
            result_text = f"✅ 计算完成！{expression} = {result}"
            return [types.TextContent(type="text", text=result_text)]
        except Exception as e:
            return [types.TextContent(type="text", text=f"❌ 计算错误: {str(e)}")]
    
    else:
        return [types.TextContent(type="text", text=f"❌ 未知工具: {name}")]
# 启动服务器
async def main():
    async with mcp.server.stdio.stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            InitializationOptions(
                server_name="my-first-skill",
                server_version="1.0.0",
                capabilities=server.get_capabilities(
                    notification_options=NotificationOptions(),
                    experimental_capabilities={},
                ),
            ),
        )

if __name__ == "__main__":
    asyncio.run(main())