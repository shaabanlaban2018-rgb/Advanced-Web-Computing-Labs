"""Playwright/CDP navigation timing. TCP/H2 and QUIC/H3 use the same Caddy port.
In Linux with permission, run netem via README for genuine loss.
"""
import argparse, csv, os
from pathlib import Path
from playwright.sync_api import sync_playwright
parser=argparse.ArgumentParser()
parser.add_argument('--profile',choices=['normal','slow','lossy'],default='normal')
parser.add_argument('--runs',type=int,default=5)
parser.add_argument('--output',default='../results/http.csv')
parser.add_argument('--url',default='https://localhost:8443/')
a=parser.parse_args()
rows=[]
with sync_playwright() as p:
    for protocol in ['h2','h3']:
        flags=['--no-sandbox','--ignore-certificate-errors','--host-resolver-rules=MAP localhost 127.0.0.1']
        if os.getenv('CERT_SPKI'): flags+=['--ignore-certificate-errors-spki-list='+os.environ['CERT_SPKI']]
        if protocol=='h2': flags+=['--disable-quic']
        else: flags+=['--enable-quic','--origin-to-force-quic-on='+a.url.split('//')[1].rstrip('/')]
        b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH') or None,args=flags)
        for i in range(a.runs):
            ctx=b.new_context(ignore_https_errors=True)
            page=ctx.new_page()
            cdp=ctx.new_cdp_session(page)
            cdp.send('Network.enable')
            cdp.send('Network.setCacheDisabled',{'cacheDisabled':True})
            if a.profile=='slow':
                cdp.send('Network.emulateNetworkConditions',{'offline':False,'latency':100,'downloadThroughput':187500,'uploadThroughput':93750})
            page.goto(a.url,wait_until='load',timeout=90000)
            d=page.evaluate("""() => {let n=performance.getEntriesByType('navigation')[0];return {protocol:n.nextHopProtocol,ttfb:n.responseStart-n.startTime,load:n.loadEventEnd-n.startTime,resources:performance.getEntriesByType('resource').length}}""")
            assert d['protocol']==protocol, d
            rows.append({'profile':a.profile,'requested':protocol,'observed':d['protocol'],'trial':i+1,'ttfb_ms':round(d['ttfb'],3),'load_ms':round(d['load'],3),'resources':d['resources']})
            print(rows[-1],flush=True)
            ctx.close()
        b.close()
f=Path(a.output); f.parent.mkdir(exist_ok=True,parents=True)
with f.open('a',newline='') as out:
    w=csv.DictWriter(out,fieldnames=rows[0]); 
    if out.tell()==0:w.writeheader()
    w.writerows(rows)
