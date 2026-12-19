#!/usr/bin/env python3
"""
Claude Code MCP Server Management Tool
Demonstrates adding, listing, and removing Model Context Protocol (MCP) servers.
"""

import json
import os
import sys

CONFIG_FILE = "mcp_config.json"

def load_config():
    """Load MCP servers configuration from local file."""
    if not os.path.exists(CONFIG_FILE):
        return {"mcpServers": {}}
    try:
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return {"mcpServers": {}}

def save_config(config):
    """Save MCP servers configuration to file."""
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2)

def list_servers():
    """List all registered MCP servers."""
    config = load_config()
    servers = config.get("mcpServers", {})
    
    if not servers:
        print("No MCP servers registered.")
        return
    
    print("\n--- Registered Claude Code MCP Servers ---")
    for name, details in servers.items():
        print(f"Server Name: {name}")
        print(f"  Command: {details.get('command')}")
        print(f"  Args: {details.get('args', [])}")
        print("-" * 40)

def add_server(name, command, args):
    """Add or update an MCP server configuration."""
    config = load_config()
    
    config.setdefault("mcpServers", {})[name] = {
        "command": command,
        "args": args
    }
    
    save_config(config)
    print(f"Successfully added/updated MCP server: {name}")

def remove_server(name):
    """Remove an MCP server configuration."""
    config = load_config()
    servers = config.get("mcpServers", {})
    
    if name in servers:
        del servers[name]
        save_config(config)
        print(f"Successfully removed MCP server: {name}")
    else:
        print(f"Server not found: {name}", file=sys.stderr)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python mcp_manager.py list")
        print("  python mcp_manager.py add <name> <command> [args...]")
        print("  python mcp_manager.py remove <name>")
        sys.exit(1)
        
    action = sys.argv[1].lower()
    
    if action == "list":
        list_servers()
    elif action == "add" and len(sys.argv) >= 4:
        server_name = sys.argv[2]
        cmd = sys.argv[3]
        arguments = sys.argv[4:]
        add_server(server_name, cmd, arguments)
    elif action == "remove" and len(sys.argv) == 3:
        server_name = sys.argv[2]
        remove_server(server_name)
    else:
        print("Invalid arguments or command.", file=sys.stderr)
        sys.exit(1)
