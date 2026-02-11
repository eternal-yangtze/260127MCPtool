import httpx
import traceback
from mcp.server.fastmcp import FastMCP


PROXY_URL = "http://127.0.0.1:7890"

# -----------------------------
# News source (Google News RSS)
# -----------------------------
GOOGLE_NEWS_RSS = (
    "https://news.google.com/rss/search"
    "?q=when:24h+source:Associated_Press"
    "&hl=en-US&gl=US&ceid=US:en"
)

# -----------------------------
# Fetch news
# -----------------------------
async def fetch_latest_news() -> str:
    """
    Fetch latest news RSS as raw string.
    """
    transport = httpx.AsyncHTTPTransport(proxy=PROXY_URL)
    # async with httpx.AsyncClient(timeout=20.0) as client:
    async with httpx.AsyncClient(transport=transport, timeout=20.0) as client:
        resp = await client.get(GOOGLE_NEWS_RSS)
        resp.raise_for_status()
        return resp.text


# -----------------------------
# MCP Tool registration
# -----------------------------
def register_news_tool(mcp: FastMCP):

    @mcp.tool()
    async def get_latest_news() -> str:
        """
        Get latest international news (raw RSS text).
        Source: Google News (Associated Press, last 24h)
        """
        try:
            return await fetch_latest_news()
        except Exception as e:
            return "Failed to fetch news:\n" + traceback.format_exc()
            # return f"Failed to fetch news: {e}"
