from aiohttp import web, WSMsgType
import asyncio, json, time
from pathlib import Path
state={'id':0,'created':time.time()*1000,'value':20}
subscribers=set()
connections={}
def track(request):
    run=request.query.get("run","demo")
    connections.setdefault(run,set()).add(str(request.transport.get_extra_info("peername")))
async def stats(request):
    return web.json_response({"tcp_connections":len(connections.get(request.query.get("run","demo"),set()))})
async def generate(app):
    while True:
        await asyncio.sleep(.25)
        state.update(id=state['id']+1,created=time.time()*1000,value=20+(state['id']%15)/2)
        data=json.dumps(state,separators=(',',':'))
        for queue in list(subscribers):
            queue.put_nowait(data)
async def startup(app):app['task']=asyncio.create_task(generate(app))
async def cleanup(app):
    app['task'].cancel()
    try: await app['task']
    except asyncio.CancelledError:pass
async def index(request):return web.FileResponse(Path(__file__).with_name('index.html'))
async def rest(request):
    track(request)
    return web.Response(text=json.dumps(state,separators=(',',':')),content_type='application/json',headers={'Cache-Control':'no-store'})
async def sse(request):
    track(request)
    response=web.StreamResponse(headers={'Content-Type':'text/event-stream','Cache-Control':'no-cache'})
    await response.prepare(request); queue=asyncio.Queue(); subscribers.add(queue)
    try:
        while True:await response.write(('data: '+await queue.get()+'\n\n').encode())
    except (ConnectionResetError,asyncio.CancelledError):pass
    finally:subscribers.discard(queue)
    return response
async def ws(request):
    track(request)
    response=web.WebSocketResponse();await response.prepare(request);queue=asyncio.Queue();subscribers.add(queue)
    async def send():
        while True:await response.send_str(await queue.get())
    task=asyncio.create_task(send())
    try:
        async for msg in response:
            if msg.type==WSMsgType.ERROR:break
    finally:task.cancel();subscribers.discard(queue)
    return response
app=web.Application();app.router.add_get('/',index);app.router.add_get('/rest',rest);app.router.add_get('/sse',sse);app.router.add_get('/ws',ws);app.router.add_get('/stats',stats);app.on_startup.append(startup);app.on_cleanup.append(cleanup)
if __name__=='__main__':web.run_app(app,host='127.0.0.1',port=8102)
