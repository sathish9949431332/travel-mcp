from mcp.server.fastmcp import FastMCP

from flights import search_flights

mcp = FastMCP("Flight MCP")


@mcp.tool()
def get_flights(limit: int = 5):
    """
    Get recent flight information from AviationStack.
    """
    return search_flights(limit)


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http"
    )