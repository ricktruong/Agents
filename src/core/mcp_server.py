""""
Math MCP Server - provides math operations to MCP clients
"""

###### MCP Server Initialization ######
from mcp.server.fastmcp import FastMCP

# Create MCP server
mcp = FastMCP("Math Server")

###### MCP Server Methods ######
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers"""
    return a * b

@mcp.tool()
def divide(a: int, b: int) -> int:
    """Divide two numbers"""
    return a / b

@mcp.tool()
def power(a: int, b: int) -> int:
    """Raise a to the power of b"""
    return a ** b

@mcp.tool()
def square_root(a: int) -> float:
    """Calculate the square root of a number"""
    return a ** 0.5

###### MCP Server Execution ######
if __name__ == "__main__":
    print("Starting Math MCP Server...")
    mcp.run(transport='stdio')