# Lab 4 - Micro-Frontends
Student: Shaaban Abu Laban (120264879)

A shell composes three Web Components: weather, alerts and profile. Each is deployed to a separate local HTTP server, and the monolithic comparison serves the exact same component code in one JavaScript bundle.
Requirements: Python 3.10+, Playwright + Chromium.
```sh
python -m pip install playwright
python -m playwright install chromium
cd src
python server.py
```
Open http://localhost:8200 (shell) and http://localhost:8204 (monolith). Individual modules are deployed at ports 8201, 8202, 8203. In a second terminal in src: `python benchmark.py`. It runs ten paired trials in clean browser contexts, checks all three components render and records JavaScript size, load and dashboard readiness times, resource count and browser transfer bytes.
The two browser screenshots in results show the same rendered dashboard.

## Git repository
The parent folder contains `coursework.bundle`, a real local Git repository bundle. See the parent README_AR.md for cloning and publishing steps. A public GitHub URL has not been created.
