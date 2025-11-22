"""Async WebSocket client demo for the Synapse exercise."""

from __future__ import annotations

import asyncio
import json
from typing import Iterable

from websockets.asyncio.client import connect


async def call_add_numbers(
    a: float,
    b: float,
    uri: str = "ws://127.0.0.1:8765",
) -> float:
    """Send (a, b) to the server and return the sum."""

    async with connect(uri) as websocket:
        await websocket.send(json.dumps({"a": a, "b": b}))
        raw_reply = await websocket.recv()

    message = json.loads(raw_reply)
    if "error" in message:
        raise RuntimeError(message["error"])
    return float(message["result"])


async def demo_calls(samples: Iterable[tuple[float, float]]) -> None:
    """Call the server for each pair and print the results."""

    for index, (a, b) in enumerate(samples, start=1):
        result = await call_add_numbers(a, b)
        print(f"#{index}: add_numbers({a}, {b}) = {result}")


if __name__ == "__main__":
    demo_pairs = [(1, 2), (3.5, 4.5), (-2, 10)]
    asyncio.run(demo_calls(demo_pairs))
