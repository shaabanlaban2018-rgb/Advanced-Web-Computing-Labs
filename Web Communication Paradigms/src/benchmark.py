import csv, json, os
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path(__file__).parent.parent/'results'
all_rows=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH') or None,args=['--no-sandbox'])
    page=b.new_page(); page.goto('http://127.0.0.1:8102')
    for trial in range(1,4):
        for m in ['REST','SSE','WebSocket']:
            d=page.evaluate('([m,t])=>run(m,t)',[m,6000]);d['trial']=trial;all_rows.append(d);print(m,trial,len(d['updates']),d['bytes'],flush=True)
    page.screenshot(path=str(out/'dashboard.png'))
    b.close()
(out/'measurements.json').write_text(json.dumps(all_rows,indent=2))
with (out/'measurements.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['trial','method','duration_ms','requests','tcp_connections','application_bytes','unique_updates','mean_latency_ms'])
    for d in all_rows:w.writerow([d['trial'],d['method'],d['duration_ms'],d['requests'],d['connections_opened'],d['bytes'],len(d['updates']),round(sum(u['latency_ms'] for u in d['updates'])/len(d['updates']),2)])
