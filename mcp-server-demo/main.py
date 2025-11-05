from mcp.server.fastmcp import FastMCP
import logging

app = FastMCP("Demo")

@app.tool()
def add(a: int, b:int) -> int:
    """Add two numbers"""
    return a + b

@app.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"

def greet_user(name: str, style: str = "friendly") -> str:
    """Generate a greeting prompt"""
    style = {
        "friendly": "please write a warm, friendly greeting",
        "formal": "please write a formal, professional greeting",
        "casual": "please write a casual, relaxed greeting"
    }
    return f"{style.get(style['friendly'])} for someone named {name}."


if __name__ == "__main__":
    logging.info("Starting Dev.to Blog Publisher MCP Server...")
    app.run(transport='stdio')
    