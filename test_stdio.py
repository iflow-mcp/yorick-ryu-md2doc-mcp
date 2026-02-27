#!/usr/bin/env python3
"""Test script to verify MCP server stdio communication."""

import asyncio
import json
import subprocess
import sys

async def test_mcp_server():
    """Test the MCP server via stdio."""
    
    # 启动服务器进程
    env = {
        "DEEP_SHARE_API_KEY": "f4e8fe6f-e39e-486f-b7e7-e037d2ec216f",
        **subprocess.os.environ
    }
    
    proc = await asyncio.create_subprocess_exec(
        sys.executable, "-m", "md2doc.server",
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        cwd="/app/auto-mcp-upload/data/11384",
        env=env
    )
    
    try:
        # 发送初始化请求
        init_request = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {
                    "name": "test-client",
                    "version": "1.0.0"
                }
            }
        }
        
        proc.stdin.write((json.dumps(init_request) + "\n").encode())
        await proc.stdin.drain()
        
        # 读取响应
        response_line = await proc.stdout.readline()
        if response_line:
            response = json.loads(response_line.decode())
            print(f"✅ Initialize response: {response.get('result', {}).get('serverInfo', {})}")
        
        # 发送列出工具请求
        tools_request = {
            "jsonrpc": "2.0",
            "id": 2,
            "method": "tools/list",
            "params": {}
        }
        
        proc.stdin.write((json.dumps(tools_request) + "\n").encode())
        await proc.stdin.drain()
        
        # 读取工具列表响应
        response_line = await proc.stdout.readline()
        if response_line:
            response = json.loads(response_line.decode())
            tools = response.get('result', {}).get('tools', [])
            print(f"✅ Found {len(tools)} tools:")
            for tool in tools:
                print(f"  - {tool.get('name')}: {tool.get('description', '')[:60]}...")
        
        # 发送关闭请求
        shutdown_request = {
            "jsonrpc": "2.0",
            "id": 3,
            "method": "shutdown",
            "params": {}
        }
        
        proc.stdin.write((json.dumps(shutdown_request) + "\n").encode())
        await proc.stdin.drain()
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False
    finally:
        proc.terminate()
        await proc.wait()

if __name__ == "__main__":
    success = asyncio.run(test_mcp_server())
    sys.exit(0 if success else 1)