#!/usr/bin/env python3
"""Test FastMCP server by directly checking registered tools."""

import os
import sys

# 添加项目路径
sys.path.insert(0, '/app/auto-mcp-upload/data/11384')

os.environ['DEEP_SHARE_API_KEY'] = 'f4e8fe6f-e39e-486f-b7e7-e037d2ec216f'

from md2doc.server import mcp

print("🔍 Checking FastMCP server...")

# 检查服务器基本信息
print(f"✅ Server name: {mcp.name}")
print(f"✅ Server version: {mcp._mcp_server.version}")

# 检查工具管理器
print(f"✅ Tool manager exists: {hasattr(mcp, '_tool_manager')}")

if hasattr(mcp, '_tool_manager'):
    # 获取工具列表
    tools = mcp._tool_manager.list_tools()
    print(f"✅ Found {len(tools)} registered tools:")

    for tool_info in tools:
        print(f"  📦 {tool_info.name}")
        print(f"     Description: {tool_info.description[:80]}...")
        print(f"     Parameters: {tool_info.parameters}")

# 检查资源管理器
if hasattr(mcp, '_resource_manager'):
    resources = mcp._resource_manager.list_resources()
    print(f"✅ Found {len(resources)} resources")

# 检查提示管理器
if hasattr(mcp, '_prompt_manager'):
    prompts = mcp._prompt_manager.list_prompts()
    print(f"✅ Found {len(prompts)} prompts")

print("\n✅ MCP server analysis complete!")
print(f"✅ Total tools: {len(mcp._tool_manager.list_tools())}")