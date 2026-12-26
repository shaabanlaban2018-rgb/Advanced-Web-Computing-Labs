# Lab 6 - WebAssembly
Student: Shaaban Abu Laban (120264879)

Compare JavaScript and AssemblyScript-compiled WASM on square matrix multiplication. Both use an identical row-major f64 triple-loop algorithm. The compiled matrix.wasm file is provided.
Requirements: Python 3.10+, Playwright + Chromium; optional Node.js 20+ and npm to regenerate WASM.
```sh
python -m pip install playwright
python -m playwright install chromium
cd src
# Optional build (rebuilds matrix.wasm):
npm install
npm run build
python -m http.server 8600 --bind 127.0.0.1
```
Open http://127.0.0.1:8600 and click Run benchmark. In a second terminal inside src, run `python benchmark.py`. It checks numerical agreement and performs seven measurement batches per size, comparing JS, WASM compute only, WASM including transfers, and copy-only time. Batching reduces timer quantization. See results/measurements.csv for all samples.

## Git repository
The parent folder contains `coursework.bundle`, a real local Git repository bundle. See the parent README_AR.md for cloning and publishing steps. A public GitHub URL has not been created.
