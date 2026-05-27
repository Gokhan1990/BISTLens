import os
import requests
from typing import Dict, Any, List

OBSIDIAN_MCP_URL = "http://localhost:3000" # Placeholder, actual implementation uses stdio via Claude, but for backend we need a way to write to vault directly.
# Wait, Obsidian MCP is meant for Claude. The backend shouldn't talk to MCP, it should write directly to the vault path.
# User said: "Storage: Obsidian vault (via MCP, backend only writes)". Since the backend runs locally, it can just write to the vault path. Or does user mean backend writes to MCP? MCP servers are usually accessed by Claude, not arbitrary backends. I will write directly to the vault path.

VAULT_PATH = os.environ.get("OBSIDIAN_VAULT_PATH", "C:\\Users\\User\\Documents\\ObsidianVault")

def write_stock_analysis(data: Dict[str, Any]):
    symbol = data["symbol"]
    trend = data["trend"]
    inds = data["indicators"]

    content = f"""# {symbol}

## Indicators
- RSI: {inds['rsi']}
- MACD: {inds['macd']}
- MA20/MA50: {inds['ma20']}/{inds['ma50']}

## Trend
- {trend}

## Summary
- Stock {symbol} is currently showing a {trend} trend with RSI at {inds['rsi']} and momentum at {inds['momentum']}%.
"""

    os.makedirs(f"{VAULT_PATH}/stocks", exist_ok=True)
    with open(f"{VAULT_PATH}/stocks/{symbol}.md", "w", encoding="utf-8") as f:
        f.write(content)

def write_daily_summary(analyses: List[Dict[str, Any]]):
    bullish = [a["symbol"] for a in analyses if a["trend"] == "bullish"]
    bearish = [a["symbol"] for a in analyses if a["trend"] == "bearish"]

    content = f"""# Daily Market Summary

## Market Overview
- Total analyzed: {len(analyses)}
- Bullish: {len(bullish)}
- Bearish: {len(bearish)}

## Bullish Stocks
{chr(10).join([f'- {s}' for s in bullish])}

## Bearish Stocks
{chr(10).join([f'- {s}' for s in bearish])}
"""

    os.makedirs(f"{VAULT_PATH}/analysis", exist_ok=True)
    with open(f"{VAULT_PATH}/analysis/daily.md", "w", encoding="utf-8") as f:
        f.write(content)

    with open(f"{VAULT_PATH}/dashboard.md", "w", encoding="utf-8") as f:
        f.write(f"# Market Dashboard\n\n![[analysis/daily]]\n")
