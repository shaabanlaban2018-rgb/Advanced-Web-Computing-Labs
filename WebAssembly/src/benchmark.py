from pathlib import Path
import os,csv
from playwright.sync_api import sync_playwright
out=Path(__file__).parent.parent/'results'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH') or None,args=['--no-sandbox'])
 page=b.new_page();page.goto('http://127.0.0.1:8600')
 rows=page.evaluate('()=>benchmark()')
 page.evaluate('(rows)=>document.querySelector("pre").textContent=JSON.stringify(rows.filter(x=>x.trial===1),null,2)',rows)
 page.screenshot(path=str(out/'browser.png'));b.close()
with (out/'measurements.csv').open('w',newline='') as f:
 w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
print(rows)
