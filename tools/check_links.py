"""Lists every link on the site that goes nowhere. Run: python3 tools/check_links.py"""
import re,os,json,subprocess,html,sys
from urllib.parse import unquote
ex=json.load(open('vercel.json'))
R=[re.compile('^'+re.sub(r':\w+\(\.\*\)|:\w+\*?','.*',r['source']).rstrip('/')+'/?$') for r in ex['redirects']]
F=[f for f in subprocess.run("git ls-files -o -c --exclude-standard '*.html' '*.htm'",shell=True,capture_output=True,text=True).stdout.split('\n') if f and os.path.exists(f)]
def ok(p):
    p=p.lstrip('/')
    return any(os.path.isfile(x) for x in(p or 'index.html',os.path.join(p,'index.html'),p.rstrip('/')+'.html')) 
M={}
for f in F:
    h=open(f,errors='ignore').read();h=re.sub(r'<!--.*?-->|<script\b(?![^>]*src).*?</script>','',h,flags=re.S)
    for a,u in re.findall(r'\b(href|src)=["\']([^"\']*)["\']',h):
        u=html.unescape(u).split('#')[0].split('?')[0]
        if not u or re.match(r'[a-z]+:|//',u) or '$' in u or '{' in u:continue
        p=unquote(u if u[0]=='/' else '/'+os.path.normpath(os.path.join(os.path.dirname(f),u))+('/' if u[-1]=='/' else ''))
        if ok(p) or any(r.match(p) for r in R):continue
        M.setdefault(p,{}).setdefault(f,0);M[p][f]+=1
print(len(F),'pages',len(M),'missing')
for k,v in sorted(M.items(),key=lambda x:-len(x[1]))[:int(sys.argv[1]) if len(sys.argv)>1 else 200]:print(len(v),k,'<-',', '.join(list(v)[:3]))
