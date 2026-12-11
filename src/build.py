import re,base64,io,os
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
s=open('logo.svg').read(); star=re.search(r' d="([^"]+)"',s).group(1)
w=open('logo-wordmark.svg').read(); ps=re.findall(r'<path d="([^"]+)" fill="([^"]+)"',w)
nova=[d for d,f in ps if f=='#373737'][0]; vent=[d for d,f in ps if f=='#FF600C' and d!=star][0]
mask='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 145 168"><path fill="#000" d="%s"/></svg>'%star
t=open('src/template.html').read()
t=t.replace('{{STAR}}',star).replace('{{NOVA}}',nova).replace('{{VENT}}',vent).replace('{{STARMASK}}','data:image/svg+xml;base64,'+base64.b64encode(mask.encode()).decode())
cache={}
def uri(m):
    f=m.group(0)
    if f not in cache:
        im=Image.open(f).convert('RGB'); im.thumbnail((1400,1400)); b=io.BytesIO(); im.save(b,'JPEG',quality=72,optimize=True,progressive=True)
        cache[f]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    return cache[f]
t=re.sub(r'images/[\w-]+\.jpg',uri,t)
open('index.html','w').write(t); print(round(len(t)/1e6,2),'MB')
