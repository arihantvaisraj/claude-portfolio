import asyncio
import json
import os
import pickle
import robin_stocks.robinhood as rh
from dotenv import load_dotenv
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# ── Load Credentials ──────────────────────────
load_dotenv()
email = os.getenv("ROBINHOOD_EMAIL")
password = os.getenv("ROBINHOOD_PASSWORD")

# ── Lazy Login ────────────────────────────────
_logged_in = False

def ensure_logged_in():
    global _logged_in
    if _logged_in:
        return
    pickle_path = os.path.expanduser("~/.tokens/robinhood.pickle")
    if os.path.exists(pickle_path):
        try:
            with open(pickle_path, "rb") as f:
                cached = pickle.load(f)
            rh.helper.set_login_state(True)
            rh.helper.update_session("Authorization", f"Bearer {cached['access_token']}")
            test = rh.profiles.load_account_profile()
            if test:
                _logged_in = True
                return
        except:
            pass
    rh.login(email, password, store_session=True)
    _logged_in = True

# ── Create MCP Server ─────────────────────────
app = Server("portfolio-server")

# ── Define Available Tools ────────────────────
@app.list_tools()
async def list_tools():
    return [
        Tool(
            name="get_portfolio_summary",
            description="Get total portfolio value in USD including cash and invested amount",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="get_holdings",
            description="Get detailed breakdown of all stock and ETF holdings",
            inputSchema={"type": "object", "properties": {}}
        ),
        Tool(
            name="get_pnl",
            description="Get profit and loss summary across all holdings",
            inputSchema={"type": "object", "properties": {}}
        )
    ]

# ── Define What Each Tool Does ────────────────
@app.call_tool()
async def call_tool(name: str, arguments: dict):

    if name == "get_portfolio_summary":
        ensure_logged_in()
        portfolio = rh.profiles.load_portfolio_profile()
        account = rh.profiles.load_account_profile()
        invested = float(portfolio["equity"])
        cash = float(account["portfolio_cash"])
        total = invested + cash
        summary = {
            "invested_usd": round(invested, 2),
            "cash_usd": round(cash, 2),
            "total_usd": round(total, 2)
        }
        return [TextContent(type="text", text=json.dumps(summary, indent=2))]

    elif name == "get_holdings":
        ensure_logged_in()
        holdings = rh.account.build_holdings()
        cleaned = {}
        for ticker, details in holdings.items():
            cleaned[ticker] = {
                "name": details["name"],
                "equity": round(float(details["equity"]), 2),
                "quantity": details["quantity"],
                "current_price": round(float(details["price"]), 2),
                "average_buy_price": round(float(details["average_buy_price"]), 2),
                "allocation_pct": round(float(details["percentage"]), 2),
                "return_pct": round(float(details["percent_change"]), 2)
            }
        return [TextContent(type="text", text=json.dumps(cleaned, indent=2))]

    elif name == "get_pnl":
        ensure_logged_in()
        holdings = rh.account.build_holdings()
        pnl_data = {}
        for ticker, details in holdings.items():
            pnl_data[ticker] = {
                "name": details["name"],
                "unrealized_pnl_usd": round(float(details["equity_change"]), 2),
                "return_pct": round(float(details["percent_change"]), 2),
                "current_value": round(float(details["equity"]), 2)
            }
        return [TextContent(type="text", text=json.dumps(pnl_data, indent=2))]

# ── Run Server ────────────────────────────────
async def main():
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())

if __name__ == "__main__":
    asyncio.run(main())