"""
The following code demonstrates how to create a simple MCP server that provides
limited calculator functionality (MCP Python SDK v2).
"""

from mcp.server import MCPServer
from mcp.server.transport_security import TransportSecuritySettings

# Disable DNS rebinding protection so the server accepts requests forwarded
# by Nginx. This is safe because port 8000 is closed externally — only Nginx
# running on localhost can reach MCPServer directly.
security = TransportSecuritySettings(enable_dns_rebinding_protection=False)

mcp = MCPServer("Calculator Server")


@mcp.tool(description="Add two numbers together")
def add(x: int, y: int) -> int:
    """Add two numbers and return the result."""
    return x + y


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8000,
        transport_security=security,
    )
