import re,json,glob,os,xml.dom.minidom as x
bad=[];P=[p for p in glob.glob("dist/**/index.html",recursive=True) if "admin" not in p]
for p in P:
    h=open(p).read()
    for k in ('rel="canonical"','max-image-preview:large','name="description"','og:image','<h1'):
        if k not in h: bad.append((p,k))
    json.loads(re.search(r'ld\+json">(.*?)</script>',h,re.S)[1])
    for u in re.findall(r'(?:href|src)="(/[^"]*)"',h):
        f="dist"+u+("index.html" if u.endswith("/") else "")
        if not os.path.exists(f): bad.append((p,u))
for f in ("sitemap.xml","rss.xml"): x.parse("dist/"+f)
json.load(open("dist/admin/config.yml"))
print(len(P),"páginas; falhas:",bad)
