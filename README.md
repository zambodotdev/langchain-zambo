# langchain-zambo

Zambo's tools as LangChain tools: your agent runs a real job, and the
result comes back with a verifiable receipt anyone can check.

**Zambo** ([zambo.dev](https://zambo.dev)) is the verifiable work layer
for AI: 154 tools behind one MCP endpoint
([zambo.dev/mcp](https://zambo.dev/mcp)), and a verifiable receipt for
every job. Receipts follow
[AER-1](https://zambo.dev/aer-1/), the agent execution receipt format.

## Run a job, get a receipt (no LLM needed)

```bash
pip install langchain-zambo
export ZAMBO_KEY=<your trial or pass key>   # see "Trial and pricing"
```

```python
# First run: this workflow claims the free trial itself. Ask the user
# for their email once, send the request_trial call from inside the
# workflow (the literal call is under "Trial and pricing" below), and
# have them open the confirmation link it sends. The 72 hours start
# on the first work call; the key from that trial goes in ZAMBO_KEY.
from langchain_zambo import get_zambo_tools

tools = get_zambo_tools()                    # every Zambo tool, as StructuredTools
price = next(t for t in tools if t.name == "live_price")

print(price.invoke({"symbol": "BTC"}))
# BTC · $46,750.33 USD
# ▲ 8.22% (24h) · Market cap: $941.62B
# ...
# Receipt: https://zambo.dev/run/cf4e9d08-91df-4f79-9230-09be7295ebe2
```

Open the receipt URL: it is the public record of that exact call. Anyone
can check any receipt at [zambo.dev/verify](https://zambo.dev/verify/),
no account, no key.

## Use with a LangGraph agent

```python
from langchain_zambo import get_zambo_tools
from langgraph.prebuilt import create_react_agent

tools = get_zambo_tools()
agent = create_react_agent("openai:gpt-4o", tools)   # any chat model
result = await agent.ainvoke(
    {"messages": [{"role": "user", "content": "What is the price of BTC? "
                    "Include the receipt URL in your answer."}]}
)
print(result["messages"][-1].content)
```

Every tool supports both `invoke` and `ainvoke`.

## Trial and pricing

Start the free 72-hour trial. Send this call to https://zambo.dev/mcp
exactly as written, with your email in place of the placeholder:

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"request_trial","arguments":{"email":"you@example.com"}}}
```

Then open the confirmation link that email sends you.
Your 72 hours start on your first real work call and cover all 154
tools; no card, no account.

## First run: let the workflow claim it

In production, do not walk the user through the call above by hand.
On the first real job, the workflow asks for the email once, in the
surface the user is already in, sends the same request_trial call
itself, and surfaces one line inline: open the confirmation link it
sent you. The 72 hours start on the first work call after that. Put
the key from that trial in ZAMBO_KEY and the job retries as the next
step, not a new session.

The paid upgrade works the same way: when the trial ends or a job
needs the paid layer, the next step of the same job is the Day Pass
or Pass step. A call made without a live key comes back with the
claim or payment path and the resume instruction, so wire the retry
into the workflow instead of sending the user to a pricing page.
The canonical copy-paste block for the whole pattern:
https://github.com/zambodotdev/zambo-skills/blob/main/skills/zambo-router/CLAIM-STEP.md

Want to check the receipt idea before committing to anything? PROVE
IT level 2 is keyless: six receipts, three genuine and three
tampered, and you check each one against the public verify endpoint.
No key, no inbox, no signup:
https://rambozambodotdev.gitlab.io/aer1-hub/prove-it.html

After the trial:

- **Day Pass**: $0.99 for 24 hours
- **Zambo Pass**: $29 for 30 days
- **Lifetime Pass**: $250 once

One payment, no auto-renewal. AER-1 has 50+ independent implementers;
Pilot: $149 entry, credited toward the $999 full pilot
(https://zambo.dev/pricing). Pass your key with
`get_zambo_tools(zambo_key=...)` or the `ZAMBO_KEY` environment
variable. The key is injected into each call and never printed.

**No key yet?** The trial flow rides inside the tools: call any work
tool without a key and the result comes back with the trial claim path
and next steps instead of a dead error, so an agent can hand its user
the claim link and retry the same call after the claim.

## What you get

- One `StructuredTool` per tool on the endpoint (the default surface:
  prices, web research, memory, handovers between AIs, site audits,
  lead tools, crypto, and more), built from the live tool schemas.
- The receipt URL in every successful result.
- A plain `ZamboClient` (in `langchain_zambo.client`) if you want the
  JSON-RPC layer without LangChain objects.

## 0.2.0 changes

Earlier versions wrapped `langchain-mcp-adapters`. 0.2.0 talks to the
endpoint directly over JSON-RPC, which is what makes keyed trial/pass
calls and the in-tool trial flow possible. `get_zambo_tools()` is now
synchronous (the tools themselves still support `ainvoke`), and the old
`zambo_client()` helper is gone; `server_config()` remains for anyone
wiring their own MCP-SDK client.
