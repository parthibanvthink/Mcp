# VThink KRA MCP Server

An MCP (Model Context Protocol) server that provides tools to access VThink organization's KRA (Key Result Area) data. Built with [FastMCP](https://github.com/jlowin/fastmcp) and served over SSE.

## Prerequisites

- Python 3.10+

## Installation

```bash
pip install -r requirements.txt
```

## Running the Server

```bash
python server.py
```

The server starts on `http://0.0.0.0:8000` using SSE transport.

### With Uvicorn

```bash
uvicorn server:app --host 0.0.0.0 --port 8000
```

## Available Tools

| Tool | Description |
|------|-------------|
| `say_hello` | Simple greeting to verify the server is running |
| `check_vthink_access` | Verify if an email has access to VThink tools (must be `@vthink.co.in`) |
| `get_user_full_info` | Fetch full user profile by email |
| `get_master_goal` | Retrieve master goals for a user by user ID |
| `get_assigned_users` | List users assigned to a given user ID |
| `get_employee_goal_list` | Get the goal list for any employee by employee ID |

## MCP Client Configuration

Add the following to your MCP client config (e.g. `mcp.json`):

```json
{
  "servers": {
    "simple-mcp": {
      "command": "python",
      "args": ["path/to/server.py"]
    }
  }
}
```

## Access Control

Only `@vthink.co.in` email addresses are authorized to use the KRA data tools.
