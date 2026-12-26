from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from functools import partial
from pathlib import Path
import threading
class Handler(SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin','*')
        self.send_header('Timing-Allow-Origin','*')
        self.send_header('Cache-Control','no-store')
        super().end_headers()
root=Path(__file__).parent
servers=[]
for port,folder in [(8200,'shell'),(8201,'weather'),(8202,'alerts'),(8203,'profile'),(8204,'standalone')]:
    s=ThreadingHTTPServer(('127.0.0.1',port),partial(Handler,directory=str(root/folder)))
    threading.Thread(target=s.serve_forever,daemon=True).start();servers.append(s)
print('Open http://localhost:8200 (micro-frontends) or http://localhost:8204 (monolith)',flush=True)
try:threading.Event().wait()
except KeyboardInterrupt:
    for s in servers:s.shutdown()
