"""langchain-zambo — Zambo's MCP tools as LangChain tools.

Zambo (https://zambo.dev) is the verifiable work layer for AI: 153 tools
behind one MCP endpoint (https://zambo.dev/mcp), and a verifiable
receipt for every job. Claim the free 72-hour trial at
https://zambo.dev/pricing/#free-trial — the timer starts after your
first successful work tool; after the trial, Day Pass $0.99 for 24
hours or Zambo Pass $29 for 30 days, one payment, no auto-renewal.

    from langchain_zambo import get_zambo_tools
    tools = get_zambo_tools()            # pass zambo_key= or set ZAMBO_KEY
    print(tools[0].invoke({...}))

0.2.0 note: tools are built on a small direct JSON-RPC client
(:class:`ZamboClient`) instead of ``langchain-mcp-adapters``. The old
``zambo_client()`` helper is gone; ``server_config()`` remains for
anyone wiring their own MCP-SDK client.
"""

from langchain_zambo.client import (
    TRIAL_CLAIM_URL,
    VERIFY_URL,
    ZAMBO_MCP_URL,
    ZamboClient,
    ZamboError,
    ZamboResult,
    server_config,
)
from langchain_zambo.tools import get_zambo_tools

__all__ = [
    "TRIAL_CLAIM_URL",
    "VERIFY_URL",
    "ZAMBO_MCP_URL",
    "ZamboClient",
    "ZamboError",
    "ZamboResult",
    "get_zambo_tools",
    "server_config",
]
__version__ = "0.2.0"
