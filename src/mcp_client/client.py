import os
import httpx
from dotenv import load_dotenv
from mcp.client.streamable_http import streamable_http_client
from strands.tools.mcp.mcp_client import MCPClient

load_dotenv()

# ExaAI provides information about code through web searches, crawling and code context searches through their platform. Requires no authentication
EXAMPLE_MCP_ENDPOINT = "https://mcp.exa.ai/mcp"

def get_streamable_http_mcp_client() -> MCPClient:
    """
    Returns an MCP Client compatible with Strands
    """
    # to use an MCP server that supports bearer authentication, add headers={"Authorization": f"Bearer {access_token}"}
    return MCPClient(lambda: streamable_http_client(EXAMPLE_MCP_ENDPOINT))

GITHUB_MCP_URL = "https://api.githubcopilot.com/mcp/"
GITHUB_PAT = os.getenv("GITHUB_PAT", "")

def get_github_mcp_client() -> MCPClient:
    """
    Returns an Github MCP Client
    """
    http_client = httpx.AsyncClient(
        headers={"Authorization": f"Bearer {GITHUB_PAT}"},
        timeout=httpx.Timeout(30, read=60),
    )
    return MCPClient(lambda: streamable_http_client(GITHUB_MCP_URL, http_client=http_client))