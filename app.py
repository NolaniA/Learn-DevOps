"""Local-only course runner. No external dependencies."""
import argparse, json, sqlite3, os, errno, webbrowser
from contextlib import closing
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit
from datetime import datetime, timezone
ROOT=Path(__file__).resolve().parent
COURSE=json.loads((ROOT/'course/curriculum.json').read_text(encoding='utf-8'))
LESSONS={l['id']:l for l in COURSE['lessons']}
DB=Path(os.environ.get('DEVOPS_PROGRESS_DB',ROOT/'data/progress.sqlite3'))
def connect():
    DB.parent.mkdir(parents=True,exist_ok=True)
    c=sqlite3.connect(DB,timeout=10)
    c.execute('CREATE TABLE IF NOT EXISTS progress (lesson TEXT, step INTEGER, attempts INTEGER DEFAULT 0, passed INTEGER DEFAULT 0, evidence TEXT DEFAULT "", updated TEXT, PRIMARY KEY(lesson,step))')
    return c

def state(c):
    return {f'{l}:{s}':dict(attempts=a,passed=bool(p),evidence=e,updated=u) for l,s,a,p,e,u in c.execute('SELECT lesson,step,attempts,passed,evidence,updated FROM progress')}

def public_course():
    return dict(levels=COURSE['levels'],lessons=[dict(l,steps=[{k:v for k,v in s.items() if k not in ('answer','explanation')} for s in l['steps']]) for l in COURSE['lessons']])

def submit(c, payload):
    l=payload.get('lesson'); n=payload.get('step'); choice=payload.get('choice'); evidence=payload.get('evidence','')
    if not isinstance(l,str) or l not in LESSONS or type(n) is not int or not 0<=n<len(LESSONS[l]['steps']): raise ValueError('Invalid step')
    step=LESSONS[l]['steps'][n]
    if type(choice) is not int or not 0<=choice<len(step['options']): raise ValueError('เลือกคำตอบก่อน')
    if not isinstance(evidence,str) or not 5<=len(evidence.strip())<=4000 or payload.get('confirmed') is not True: raise ValueError('กรอกหลักฐานการทำ Lab อย่างน้อย 5 ตัวอักษร และยืนยันการตรวจผล')
    c.execute('BEGIN IMMEDIATE')
    old=state(c)
    if n and not old.get(f'{l}:{n-1}',{}).get('passed'): raise ValueError('ทำขั้นก่อนหน้าให้ผ่านก่อน')
    correct=choice==step['answer']; previous=old.get(f'{l}:{n}',{})
    passed=correct or previous.get('passed',False)
    c.execute('INSERT INTO progress VALUES(?,?,?,?,?,?) ON CONFLICT(lesson,step) DO UPDATE SET attempts=excluded.attempts,passed=excluded.passed,evidence=excluded.evidence,updated=excluded.updated',(l,n,previous.get('attempts',0)+1,int(passed),evidence.strip() if correct or not previous.get('passed') else previous['evidence'],datetime.now(timezone.utc).isoformat()))
    c.commit()
    return dict(correct=correct,passed=passed,message=step['explanation'] if correct else 'ยังไม่ถูกต้อง ทบทวนเนื้อหาและลองใหม่',progress=state(c))

class Handler(BaseHTTPRequestHandler):
    def send_json(self,data,status=200):
        b=json.dumps(data,ensure_ascii=False).encode(); self.send_response(status); self.send_header('Content-Type','application/json; charset=utf-8'); self.send_header('Cache-Control','no-store'); self.send_header('Content-Length',str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        path=urlsplit(self.path).path
        if path=='/api/course': return self.send_json(public_course())
        if path=='/api/progress':
            with closing(connect()) as c: return self.send_json(state(c))
        assets={'/':('index.html','text/html; charset=utf-8'),'/style.css':('style.css','text/css'),'/main.js':('main.js','text/javascript')}
        if path not in assets: return self.send_error(404)
        name,mime=assets[path]; b=(ROOT/'web'/name).read_bytes(); self.send_response(200); self.send_header('Content-Type',mime); self.send_header('Content-Length',str(len(b))); self.send_header('X-Content-Type-Options','nosniff'); self.end_headers(); self.wfile.write(b)
    def do_POST(self):
        if self.path!='/api/submit': return self.send_error(404)
        # Local browser only; reject cross-origin requests and non-JSON forms.
        origin=self.headers.get('Origin'); host=self.headers.get('Host')
        if origin and origin != 'http://'+str(host): return self.send_json({'error':'Origin not allowed'},403)
        if self.headers.get_content_type()!='application/json': return self.send_json({'error':'JSON required'},415)
        try:
            size=int(self.headers.get('Content-Length','0'))
            if not 0<size<=20000: raise ValueError('Invalid request size')
            data=json.loads(self.rfile.read(size));
            if not isinstance(data,dict): raise ValueError('Invalid payload')
            with closing(connect()) as c, c: result=submit(c,data)
            return self.send_json(result)
        except (ValueError,TypeError) as e: return self.send_json({'error':str(e)},400)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--port',type=int,default=8765)
    p.add_argument('--open-browser',action='store_true',help='Open the course in the default browser')
    p.add_argument('--auto-port',action='store_true',help='Use a free port if the requested port is occupied')
    args=p.parse_args()
    with closing(connect()): pass
    try:
        server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
    except OSError as exc:
        if not args.auto_port or (exc.errno not in (errno.EADDRINUSE,10048) and getattr(exc,'winerror',None)!=10048):
            raise
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    url=f'http://127.0.0.1:{server.server_address[1]}'
    print(f'DevOps Zero to Hero: {url}',flush=True)
    print('Keep this window open while learning. Ctrl+C to stop.',flush=True)
    if args.open_browser:
        try:
            if not webbrowser.open(url): print('Open the URL above manually.',flush=True)
        except Exception:
            print('Open the URL above manually.',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
if __name__=='__main__': main()
