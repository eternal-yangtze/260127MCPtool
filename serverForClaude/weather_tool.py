from typing import Any
import httpx
import os
import sys

from mcp.server.fastmcp import FastMCP

# -----------------------------
# Weather API (Open-Meteo)
# -----------------------------
async def fetch_weather(latitude: float, longitude: float) -> dict[str, Any]:
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        "&current_weather=true"
        "&hourly=temperature_2m"
    )

    async with httpx.AsyncClient(timeout=30.0, trust_env=False) as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.json()


# ⚠️ 关键：不在这里 new MCP，而是接收外部传进来的
def register_weather_tool(mcp: FastMCP):

    print("HTTP_PROXY =", os.environ.get("HTTP_PROXY"), file=sys.stderr)
    print("HTTPS_PROXY =", os.environ.get("HTTPS_PROXY"), file=sys.stderr)


    # -----------------------------
    # MCP Tool
    # -----------------------------
    @mcp.tool()
    async def get_current_weather(latitude: float, longitude: float) -> str:
        debug_lines = []

        debug_lines.append("=== ENV DEBUG in get_current_weather ===")
        debug_lines.append(f"HTTP_PROXY={os.environ.get('HTTP_PROXY')}")
        debug_lines.append(f"HTTPS_PROXY={os.environ.get('HTTPS_PROXY')}")
        debug_lines.append(f"ALL_PROXY={os.environ.get('ALL_PROXY')}")

        try:
            data = await fetch_weather(latitude, longitude)

            debug_lines.append("\n=== RESPONSE KEYS ===")
            debug_lines.append(", ".join(data.keys()))

            if "current_weather" in data:
                w = data["current_weather"]
                debug_lines.append("\n=== PARSED WEATHER ===")
                debug_lines.append(
                    f"Temperature: {w['temperature']}°C\n"
                    f"Wind Speed: {w['windspeed']} km/h\n"
                    f"Wind Direction: {w['winddirection']}°"
                )
            else:
                hourly = data.get("hourly", {})
                temps = hourly.get("temperature_2m")
                debug_lines.append("\n=== PARSED WEATHER (fallback) ===")
                if temps:
                    debug_lines.append(f"Temperature: {temps[-1]}°C")
                else:
                    debug_lines.append("No temperature data available")

        except Exception as e:
            debug_lines.append("\n=== EXCEPTION ===")
            debug_lines.append(str(e))

        return "\n".join(debug_lines)

# -----------------------------
# 3. Core parsing logic（重点）
# -----------------------------
def parse_weather(data: dict[str, Any]) -> str:
    """
    Parse Open-Meteo response with defensive logic.
    """
    # 优先 current_weather
    if "current_weather" in data:
        w = data["current_weather"]
        return (
            # f"inner test:{w}\n"
            f"Temperature: {w['temperature']}°C\n"
            f"Wind Speed: {w['windspeed']} km/h\n"
            f"Wind Direction: {w['winddirection']}°"
        )

    # fallback：hourly
    hourly = data.get("hourly", {})
    temps = hourly.get("temperature_2m")

    if temps:
        return f"Temperature (hourly fallback): {temps[-1]}°C"

    return "Weather data unavailable (no usable fields)"  
