import asyncio
from aiohttp import web
from pathlib import Path
# A fixed pseudo-random cycle: 6 of every 20 attempts fail (30%).
FAIL={2,5,8,12,16,19}
counts={}
async def index(request):return web.FileResponse(Path(__file__).with_name('index.html'))
async def reset(request):counts[request.query.get('run','demo')]=0;return web.json_response({'reset':True})
async def data(request):
    run=request.query.get('run','demo')
    i=counts.get(run,0)+1;counts[run]=i
    if (i-1)%20+1 in FAIL:
        if i%2==0:
            await asyncio.sleep(.65);return web.json_response({'error':'delayed response'},status=503)
        return web.json_response({'error':'temporary failure'},status=503)
    return web.json_response({'value':100+i,'attempt':i},headers={'Cache-Control':'no-store'})
app=web.Application();app.router.add_get('/',index);app.router.add_get('/reset',reset);app.router.add_get('/data',data)
if __name__=='__main__':web.run_app(app,host='127.0.0.1',port=8108)
