# Lab 8 - Timeouts, Retries and Fallback
Student: Shaaban Abu Laban (120264879)

The endpoint deliberately fails six of every 20 attempts using a repeatable cycle (503 or a delayed response). The protected client uses AbortController (250 ms), up to three retries after its first attempt, 50 ms retry delay, and the most recent successful value as fallback.
Requirements: Python 3.10+, aiohttp, Playwright + Chromium.
```sh
python -m pip install aiohttp playwright
python -m playwright install chromium
cd src
python server.py
```
Open http://127.0.0.1:8108. Click the 20-request tests, observe results, then select Offline in Chrome DevTools and click Protected request after a successful protected run. In a second terminal in src: `python benchmark.py`. This runs 20 requests for each mode and uses the actual Chrome DevTools Protocol to set Offline.
The cache is memory-only. Reloading clears it; a stale value is not a successful network response. Results include 40 request records and the offline test.

## Git repository
The parent folder contains `coursework.bundle`, a real local Git repository bundle. See the parent README_AR.md for cloning and publishing steps. A public GitHub URL has not been created.
