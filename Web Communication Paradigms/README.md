# Lab 2 - Web Communication Paradigms
Student: Shaaban Abu Laban (120264879)

Compare REST polling, SSE and WebSocket using the same live temperature sensor simulator.
Requirements: Python 3.10+, aiohttp, Playwright + Chromium.
```sh
python -m pip install aiohttp playwright
python -m playwright install chromium
cd src
python server.py
```
Open http://127.0.0.1:8102 and click each method. In a second terminal in src, use `python benchmark.py`.
The benchmark observes each method for 6 seconds, three times. It stores every unique update's latency and application message bytes. The server records distinct client TCP connections; the stats request is not part of the feed. Bytes exclude TCP/IP, TLS and HTTP headers. REST polling can miss updates, so compare delivery coverage as well as latency.
The server uses a deterministic sensor generator every 250 ms, while polling runs every 500 ms.

## Git repository
The parent folder contains `coursework.bundle`, a real local Git repository bundle. See the parent README_AR.md for cloning and publishing steps. A public GitHub URL has not been created.
