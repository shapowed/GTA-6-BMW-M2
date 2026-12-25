import http.server,sys,json,threading,subprocess,os
# serve.py <exe> <patch.py or -> <scenario.js> <outdir> name=path...
exe,patch,scen,OUT=sys.argv[1:5];files=dict(a.split('=',1) for a in sys.argv[5:])
b=open(exe,'rb').read();h=b.find(b'<!doctype html');e=b.find(b'</html>',27249000)+7
page=b[h:e];c0=page.find(b'<meta http-equiv="Content-Security-Policy"');c1=page.find(b'>',c0)+1
page=(page[:c0]+page[c1:]).decode('utf-8')
if patch!='-':
    ns={};exec(open(patch,encoding='utf-8').read(),ns);page=ns['apply'](page)
harness='''<script>(async()=>{
const post=(k,o)=>fetch('/log/'+k,{method:'POST',body:typeof o==='string'?o:JSON.stringify(o)});
window.confirm=()=>true;window.addEventListener('error',e=>post('error',String(e.message)));
window.addEventListener('unhandledrejection',e=>post('reject',String(e.reason&&e.reason.stack||e.reason)));
const sleep=ms=>new Promise(r=>setTimeout(r,ms)),V=VW,q=s=>document.querySelector(s);
const bin=(n,u8)=>fetch('/bin/'+n,{method:'POST',body:u8}),get=async n=>(await fetch('/f/'+n)).arrayBuffer();
try{'''+open(scen,encoding='utf-8').read()+'''}catch(x){await post('fatal',String(x&&x.stack||x))}
await post('done','1')})()</script>'''
i=page.rfind('</body>');page=(page[:i]+harness+page[i:]).encode()
done=threading.Event()
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        n=s.path[3:];d=page if s.path=='/' else open(files[n],'rb').read() if s.path.startswith('/f/') and n in files else None
        s.send_response(200 if d else 404);s.send_header('Content-Type','text/html; charset=utf-8' if s.path=='/' else 'application/octet-stream');s.end_headers();s.wfile.write(d or b'')
    def do_POST(s):
        d=s.rfile.read(int(s.headers['Content-Length']));s.send_response(200);s.end_headers()
        if s.path.startswith('/bin/'):
            open(OUT+'/'+os.path.basename(s.path),'wb').write(d);print('saved',s.path,len(d),flush=True);return
        k=s.path[5:];print('['+k+']',d.decode()[:9000],flush=True)
        if k=='done':done.set()
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=sv.serve_forever,daemon=True).start()
p=subprocess.Popen(['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe','--headless=new','--user-data-dir='+OUT+'/edge','--no-first-run','--lang=en-US','--window-size=1600,900','--enable-unsafe-swiftshader','--disable-background-networking','--disable-sync','--host-resolver-rules=MAP * ~NOTFOUND , EXCLUDE 127.0.0.1','http://127.0.0.1:%d/'%sv.server_port],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('finished',done.wait(95));subprocess.run(['taskkill','/T','/F','/PID',str(p.pid)],capture_output=True)
