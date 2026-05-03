# Claude Portfolio Tool

A personal portfolio dashboard that connects Robinhood to Claude via MCP, allowing real-time portfolio analysis through natural conversation.

## What it does
- Fetches live holdings from Robinhood
- Displays portfolio summary with cash and invested breakdown
- Exposes three tools to Claude: portfolio summary, holdings breakdown, and P&L
- Allows conversational portfolio analysis directly in Claude Desktop

## Files
- `fx_rates.py` — live currency rate fetch (learning exercise)
- `robin_portfolio_summary.py` — formatted portfolio dashboard in terminal
- `robin_portfolio_mcp_server.py` — MCP server connecting Robinhood to Claude Desktop

## Setup
1. Clone this repo
2. Create a virtual environment: `python3 -m venv .venv`
3. Activate it: `source .venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and fill in your Robinhood credentials
6. Add the MCP server path to your Claude Desktop config
7. Restart Claude Desktop

## Requirements
See `requirements.txt`

## Built by
Arihant — a non-engineer TPM who built this from scratch with zero prior coding experience.
