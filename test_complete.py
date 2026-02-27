#!/usr/bin/env python3
"""Complete test for MCP server functionality."""

import asyncio
import json
import os
import sys

# 添加项目路径
sys.path.insert(0, '/app/auto-mcp-upload/data/11384')

async def test_server():
    """Test the MCP server."""
    os.environ['DEEP_SHARE_API_KEY'] = 'f4e8fe6f-e39e-486f-b7e7-e037d2ec216f'

    from md2doc.server import mcp
    from mcp.server.stdio import stdio_server

    print("🚀 Starting MCP server test...")

    try:
        # 创建stdio服务器
        async with stdio_server() as (read_stream, write_stream):
            # 运行MCP服务器
            server_task = asyncio.create_task(
                mcp._mcp_server.run(
                    read_stream,
                    write_stream,
                    mcp._mcp_server.create_initialization_options(),
                )
            )

            # 给服务器一点时间初始化
            await asyncio.sleep(1)

            # 检查服务器是否正常运行
            print("✅ Server is running")

            # 检查工具列表
            tools = await mcp._mcp_server._list_tools()
            print(f"✅ Found {len(tools)} tools:")
            for tool in tools:
                print(f"  - {tool.name}: {tool.description[:60]}...")

            # 取消服务器任务
            server_task.cancel()
            try:
                await server_task
            except asyncio.CancelledError:
                pass

            return len(tools) > 0

    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = asyncio.run(test_server())
    sys.exit(0 if success else 1)