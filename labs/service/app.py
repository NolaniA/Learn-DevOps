import json, os, threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
count=0
lock=threading.Lock()
def route(path):
    if path=='/health': return 200,{'status':'ok'}
    if path=='/': return 200,{'version':os.getenv('APP_VERSION','1'),'instance':os.getenv('APP_INSTANCE','local')}
    return 404,{'error':'not found'}
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        global count
        path=urlsplit(self.path).path
        if path=='/metrics':
            with lock: body=f'# TYPE lab_http_requests_total counter\nlab_http_requests_total {count}\n'.encode()
            status=200; content='text/plain; version=0.0.4'
        else:
            with lock: count+=1
            status,payload=route(path); body=json.dumps(payload).encode(); content='application/json'
        self.send_response(status); self.send_header('Content-Type',content); self.send_header('Content-Length',str(len(body))); self.end_headers(); self.wfile.write(body)
if __name__=='__main__':
    server=ThreadingHTTPServer((os.getenv('APP_HOST','127.0.0.1'),8000),Handler)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
