import csv,os
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).parent;out=root.parent/'results';rows=[]
sizes={'micro':sum(p.stat().st_size for p in [root/'shell/app.js',root/'weather/weather.js',root/'alerts/alerts.js',root/'profile/profile.js']),'monolith':(root/'standalone/app.js').stat().st_size}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME_PATH') or None,args=['--no-sandbox'])
 for i in range(10):
  for name,port in [('micro',8200),('monolith',8204)]:
   ctx=b.new_context();page=ctx.new_page();page.goto(f'http://localhost:{port}',wait_until='load')
   d=page.evaluate("""()=>{const n=performance.getEntriesByType('navigation')[0];const r=performance.getEntriesByType('resource');return {load:n.loadEventEnd,ready:performance.getEntriesByName('dashboard-ready')[0].startTime,requests:r.length+1,transferred:n.transferSize+r.reduce((sum,v)=>sum+v.transferSize,0),text:document.querySelector('main').innerText}}""")
   assert 'Temperature: 24 C' in d['text'] and 'No active alerts' in d['text'] and 'Student dashboard' in d['text'],d
   rows.append([i+1,name,sizes[name],round(d['load'],3),round(d['ready'],3),d['requests'],d['transferred']])
   if i==0:page.screenshot(path=str(out/f'{name}.png'))
   ctx.close()
 b.close()
with (out/'measurements.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['trial','architecture','js_bundle_bytes','load_ms','ready_ms','requests','transferred_bytes']);w.writerows(rows)
print(rows)
