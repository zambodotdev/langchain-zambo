"""Zambo's MCP tools as LangChain ``StructuredTool`` objects."""

from __future__ import annotations

import asyncio
from typing import Any, Dict, List, Optional

from langchain_core.tools import StructuredTool

from .client import ZAMBO_MCP_URL, ZamboClient
from .schema import args_model


def _make_tool(client: ZamboClient, spec: Dict[str, Any]) -> StructuredTool:
    name = spec["name"]
    description = (spec.get("description") or name).strip()
    if len(description) > 1024:
        description = description[:1021] + "..."
    model = args_model(name, spec.get("inputSchema"))

    def _run(**kwargs: Any) -> str:
        clean = {k: v for k, v in kwargs.items() if v is not None}
        return client.call_tool_text(name, clean)

    async def _arun(**kwargs: Any) -> str:
        return await asyncio.to_thread(_run, **kwargs)

    return StructuredTool.from_function(
        func=_run,
        coroutine=_arun,
        name=name,
        description=description,
        args_schema=model,
    )


def get_zambo_tools(
    zambo_key: Optional[str] = None,
    url: str = ZAMBO_MCP_URL,
    client: Optional[ZamboClient] = None,
) -> List[StructuredTool]:
    """Load every tool on the Zambo endpoint as a LangChain tool.

    Args:
        zambo_key: A Zambo trial or pass key. Defaults to the
            ``ZAMBO_KEY`` environment variable. Without a key, work
            tools return the free-trial claim path
            (https://zambo.dev/pricing/#free-trial) in their result
            instead of failing.
        url: MCP endpoint override (self-hosted compatible endpoints).
        client: A pre-built :class:`ZamboClient` to reuse.

    Example:
        tools = get_zambo_tools()
        price = next(t for t in tools if t.name == "live_price")
        print(price.invoke({"symbol": "BTC"}))
    """
    client = client or ZamboClient(zambo_key=zambo_key, url=url)
    return [_make_tool(client, spec) for spec in client.list_tools()]
