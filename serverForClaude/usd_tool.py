from typing import Any
import httpx
import os
import sys

from mcp.server.fastmcp import FastMCP

# -----------------------------
# Load supported currencies dynamically
# -----------------------------
async def load_supported_currencies() -> dict[str, str]:
    """
    Load supported currency codes from Frankfurter API.
    Returns: { "CNY": "Chinese Renminbi Yuan", ... }
    """
    url = "https://api.frankfurter.app/currencies"

    async with httpx.AsyncClient(timeout=20.0, trust_env=False) as client:
        resp = await client.get(url)
        resp.raise_for_status()
        return resp.json()

async def fetch_usd(currency: str|None = None) -> str:
    """
        Get exchange rate: 1 USD = X <currency>
    """
    await ensure_loaded()

    key = currency.strip().lower()
    code = alias_map.get(key)

    if code is None:
        supported = ", ".join(sorted(supported_currencies.keys()))
        return (
            f"Unsupported currency: {currency}\n"
            f"Supported codes include: {supported}"
        )

    url = "https://api.frankfurter.app/latest"
    params = {
        "from": "USD",
        "to": code
    }

    async with httpx.AsyncClient(timeout=20.0, trust_env=False) as client:
        resp = await client.get(url, params=params)
        resp.raise_for_status()
        data = resp.json()

    rate = data.get("rates", {}).get(code)
    if rate is None:
        return f"No exchange rate found for {code}"

    return f"1 USD = {rate} {code}"




# -----------------------------
# Human-friendly alias mapping
# -----------------------------
def build_alias_map(code_to_name: dict[str, str]) -> dict[str, str]:
    """
    Build alias → currency code mapping.
    """
    alias = {}

    for code, name in code_to_name.items():
        code_upper = code.upper()
        name_lower = name.lower()

        # Direct mappings
        alias[code_lower := code.lower()] = code_upper
        alias[code_upper] = code_upper

        # English full name
        alias[name_lower] = code_upper

        # Common manual additions
        if code_upper == "CNY":
            alias.update({
                "人民币": "CNY",
                "rmb": "CNY",
                "yuan": "CNY",
            })
        if code_upper == "JPY":
            alias["日元"] = "JPY"
        if code_upper == "EUR":
            alias["欧元"] = "EUR"
        if code_upper == "GBP":
            alias["英镑"] = "GBP"
        if code_upper == "KRW":
            alias["韩元"] = "KRW"
        if code_upper == "CHF":
            alias["法郎"] = "CHF"

    # print(alias)
    return alias

supported_currencies: dict[str, str] = {}
alias_map: dict[str, str] = {}

async def ensure_loaded():
    global supported_currencies, alias_map
    if not supported_currencies:
        supported_currencies = await load_supported_currencies()
        alias_map = build_alias_map(supported_currencies)

# -----------------------------
# MCP Tool registration
# -----------------------------
def register_usd_tool(mcp: FastMCP):

    # ⚠️ MCP 启动时缓存一次
    

    @mcp.tool()
    async def get_usd_rate(currency: str = "人民币") -> str:
        """
        Get exchange rate: 1 USD = X <currency>
        """
        try:
            return await fetch_usd(currency)
        except Exception:
            import traceback
            return traceback.format_exc()
        # return await fetch_usd(currency)
