import os,json,csv
from pathlib import Path
from playwright.sync_api import sync_playwright
out=Path(__file__).parent.parent/'results'
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH') or None,args=['--no-sandbox'])
 ctx=b.new_context();pg=ctx.new_page();pg.goto('http://127.0.0.1:8108')
 plain=pg.evaluate("()=>runBatch('plain')")
 protected=pg.evaluate("()=>runBatch('protected')")
 # Chrome DevTools protocol offline mode, not a simulated JS exception.
 cdp=ctx.new_cdp_session(pg);cdp.send('Network.enable');cdp.send('Network.emulateNetworkConditions',{'offline':True,'latency':0,'downloadThroughput':0,'uploadThroughput':0})
 offline=pg.evaluate("()=>protectedFetch('protected')")
 pg.evaluate('(d)=>show(d)',offline);pg.screenshot(path=str(out/'offline.png'))
 cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':0,'downloadThroughput':-1,'uploadThroughput':-1})
 pg.evaluate('(d)=>show(d)',{'plain':{s:sum(x['status']==s for x in plain) for s in ['success','failed','fallback']},'protected':{s:sum(x['status']==s for x in protected) for s in ['success','failed','fallback']},'offline':offline})
 pg.screenshot(path=str(out/'summary.png'));b.close()
(out/'measurements.json').write_text(json.dumps({'plain':plain,'protected':protected,'offline':offline},indent=2))
with (out/'measurements.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['mode','request','status','attempts','retries','value','elapsed_ms'])
 for d in plain+protected:w.writerow([d[k] for k in ['mode','request','status','attempts','retries','value']]+[round(d['elapsed_ms'],2)])
print('offline',offline)
