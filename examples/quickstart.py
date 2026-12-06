"""Quickstart: run one real Zambo job from LangChain, get the receipt.

    pip install langchain-zambo
    export ZAMBO_KEY=<your trial or pass key>   # free 72h trial:
    # https://zambo.dev/pricing/#free-trial
    python quickstart.py

Without a key the call still returns — with the trial claim path inside
the result instead of an error.
"""
from langchain_zambo import get_zambo_tools


def main():
    tools = get_zambo_tools()                 # ZAMBO_KEY env var, or zambo_key=
    print(f"loaded {len(tools)} Zambo tools")

    price = next(t for t in tools if t.name == "live_price")
    result = price.invoke({"symbol": "BTC"})
    print(result)                             # ends with the receipt URL
    # Check the receipt anywhere: https://zambo.dev/verify/


if __name__ == "__main__":
    main()
