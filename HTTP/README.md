# Lab 1 - HTTP/2 vs HTTP/3
Student: Shaaban Abu Laban (120264879)

## Objective
Measure page load time and time to first byte (TTFB) with the same resources over real HTTP/2 and HTTP/3.

## Requirements
Python 3.10+, Caddy 2.10.2 (or another recent release with HTTP/3), Chromium and Playwright. Install Python dependencies with:
```sh
python -m pip install playwright cryptography
python -m playwright install chromium
```
Download Caddy from https://caddyserver.com/download and put it on PATH.

## Run (two terminals)
Terminal 1:
```sh
cd src
python make_site.py
caddy run --config Caddyfile --adapter caddyfile
```
Open https://localhost:8443/ in Chrome for a manual demonstration. This uses a local development certificate; never disable certificate checks for production websites. Chrome's Network panel can show the Protocol column and load timing.

Terminal 2 (Linux Bash):
```sh
cd src
export CERT_SPKI=$(python cert_pin.py "$HOME/.local/share/caddy/certificates/local/localhost/localhost.crt")
python benchmark.py --profile normal --runs 3 --output ../results/retest.csv
python benchmark.py --profile slow --runs 3 --output ../results/retest.csv
```
On Windows, locate Caddy's data directory (see `caddy environ` and Caddy's logs) and run `python cert_pin.py PATH_TO_LOCALHOST_CERT.crt`; set the printed value as environment variable CERT_SPKI in PowerShell (`$env:CERT_SPKI="VALUE"`). Set CHROME_PATH only if using a system Chrome executable; otherwise Playwright's browser is used.

For the user-space impairment demonstration, leave Caddy running and start `python impairment_proxy.py` in a third terminal. Run:
```sh
python benchmark.py --profile lossy --url https://localhost:8444/ --runs 3 --output ../results/retest.csv
```
This intentionally drops about 3% of QUIC UDP datagrams and delays about 3% of TCP chunks by 200 ms. The TCP delays are a loss-like approximation, **not** TCP packet drops. The included results use this proxy because kernel netem was unavailable.

For a fair real packet-loss comparison, in an isolated Linux environment with admin capability, leave the server running, apply netem to its loopback interface and run both protocols on the original direct URL, then remove the rule even if testing fails:
```sh
sudo tc qdisc add dev lo root netem loss 3%
python benchmark.py --profile lossy --runs 3 --output ../results/netem_retest.csv
sudo tc qdisc del dev lo root
```
This affects all loopback traffic while enabled. The report's proxy run is not represented as a netem result.

## Files
- src/: Caddy configuration, deterministic page generator, benchmark and network-impairment proxy.
- results/http.csv: actual browser Navigation Timing and detected nextHopProtocol.
- results/impairment_log.txt: observed proxy counters.
- Lab_Report.pdf: objective, setup, results and analysis.

## Git repository
The parent folder contains `coursework.bundle`, a real local Git repository bundle. See the parent README_AR.md for cloning and publishing steps. A public GitHub URL has not been created.
