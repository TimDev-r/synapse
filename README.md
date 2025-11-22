# Synapse WebSocket Exercise

Minimal async WebSocket server/client pair that exposes a simple `add_numbers(a, b)` function over the network. Built with Python 3.9.6 but only uses features compatible with Python 3.10+.

## Requirements

- Python 3.9+ (tested on 3.9.6)
- `pip` for installing dependencies

## Setup

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```

Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the server

macOS / Linux:

```bash
source .venv/bin/activate
python3 -m synapse_ws.server
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
python -m synapse_ws.server
```

The server listens on `ws://127.0.0.1:8765` and prints a short banner on startup.

## Running the client demo

Use a second terminal with the virtual environment activated while the server is running:

macOS / Linux:

```bash
source .venv/bin/activate
python3 -m synapse_ws.client
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
python -m synapse_ws.client
```

Sample output captured from an actual run:

```
#1: add_numbers(1, 2) = 3.0
#2: add_numbers(3.5, 4.5) = 8.0
#3: add_numbers(-2, 10) = 8.0
```

Each line shows a request sent over WebSocket and the sum returned by the server. Modify `demo_pairs` in `synapse_ws/client.py` to try other inputs.

### Error handling

The server rejects malformed JSON, missing fields, and non-finite numbers (NaN/inf). In those cases it responds with `{"error": ...}` so the client can raise a clear exception.

## Running tests

macOS / Linux:

```bash
source .venv/bin/activate
pytest tests
```

Windows (PowerShell):

```powershell
.venv\Scripts\Activate.ps1
pytest tests
```

This suite covers pure addition helper, full client/server round trip plus invalid payload handling. All tests run against in-process WebSocket servers spun up by `pytest-asyncio`.
