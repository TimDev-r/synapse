import json

import pytest
from websockets.asyncio.client import connect
from websockets.asyncio.server import serve

from synapse_ws.client import call_add_numbers
from synapse_ws.server import _handle_connection, add_numbers


def test_add_numbers_basic():
    assert add_numbers(2, 3) == 5
    assert add_numbers(-1, 1.5) == pytest.approx(0.5)


@pytest.mark.asyncio
async def test_call_add_numbers_round_trip():
    host, port = "127.0.0.1", 9876
    uri = f"ws://{host}:{port}"

    async with serve(_handle_connection, host, port):
        result = await call_add_numbers(4, 6, uri=uri)

    assert result == 10


@pytest.mark.asyncio
async def test_invalid_payload_handling():
    host, port = "127.0.0.1", 9877
    uri = f"ws://{host}:{port}"

    async with serve(_handle_connection, host, port):
        async with connect(uri) as websocket:
            await websocket.send("not-json")
            message = json.loads(await websocket.recv())

    assert "error" in message