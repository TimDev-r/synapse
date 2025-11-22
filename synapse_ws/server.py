"""Minimal asyncio WebSocket server for the Synapse exercise."""

from __future__ import annotations

import asyncio
import json
import math

from websockets.asyncio.server import ServerConnection, serve


def add_numbers(a: float, b: float) -> float:
    """Return the sum of two numbers."""

    return a + b


async def _handle_connection(websocket: ServerConnection) -> None:
    """Handle incoming messages from a single client."""

    async for raw_message in websocket:
        try:
            payload = json.loads(raw_message)
            a = float(payload["a"])
            b = float(payload["b"])
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            await websocket.send(json.dumps({"error": f"invalid payload: {exc}"}))
            continue

        if not math.isfinite(a) or not math.isfinite(b):
            await websocket.send(json.dumps({"error": "inputs must be finite numbers"}))
            continue

        result = add_numbers(a, b)
        await websocket.send(json.dumps({"result": result}))


async def run_server(host: str = "127.0.0.1", port: int = 8765) -> None:
    """Start the WebSocket server and serve forever."""

    async with serve(_handle_connection, host, port):
        print(f"Server listening on ws://{host}:{port}")
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(run_server())
