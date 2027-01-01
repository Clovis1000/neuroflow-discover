import json,os,shutil,glob,html,re,datetime as dt
from pathlib import Path
import markdown
from PIL import Image
SITE=os.getenv("SITE_URL","https://neuroflow-discover.pages.dev").rstrip("/")
REPO=os.getenv("GITHUB_REPO","USUARIO/neuroflow-discover")
P="https://neuroflowbyanvitec.pythonanywhere.com/plataforma"
CATS={"inteligencia-artificial":"Inteligência Artificial","mercados-financeiros":"Mercados Financeiros","tecnologia-quantitativa":"Tecnologia Quantitativa","gestao-de-riscos":"Gestão de Riscos","inovacao-tecnologica":"Inovação Tecnológica","neuroflow":"NeuroFlow","anvitec-institucional":"Anvitec Institucional","parcerias-e-investimentos":"Parcerias e Investimentos"}
MAIL=json.load(open("content/site.json")).get("email","")
e=html.escape
now=dt.datetime.now(dt.timezone(dt.timedelta(hours=-3))).replace(tzinfo=None)
D=Path("dist");shutil.rmtree(D,ignore_errors=True);shutil.copytree("static",D)
A=[]
for f in glob.glob("content/articles/*.json"):
    a=json.load(open(f));a["slug"]=Path(f).stem;a["dt"]=dt.datetime.fromisoformat(a["date"][:16])
    if not a.get("draft") and a["dt"]<=now: A.append(a)
A.sort(key=lambda a:a["dt"],reverse=True)
def iso(s): return s[:16]+":00-03:00"
def page(path,title,desc,body,img="/img/og.webp",ld=[],crumb=None,typ="website"):
    url=SITE+path
    ld=[{"@type":"Organization","@id":SITE+"/#org","name":"Anvitec Segurança Ltda.","url":SITE}]+ld
    if crumb: ld.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate([("Início","/")]+crumb)]})
    j=json.dumps({"@context":"https://schema.org","@graph":ld},ensure_ascii=False).replace("<","\\u003c")
    cur=lambda u:' aria-current="page"' if u==path else ""
    nav="".join(f'<a href="/categoria/{k}/"{cur(f"/categoria/{k}/")}>{v}</a>' for k,v in CATS.items())
    t,d=e(title),e(desc)
    out=D/path.strip("/")/"index.html";out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="google-site-verification" content="ZawtIrdTtFESfSXZXuQyo5SDEcclY6zqZEUF5ziTKag"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t}</title><meta name="description" content="{d}"><meta name="robots" content="index,follow,max-image-preview:large"><link rel="canonical" href="{url}">
<meta property="og:type" content="{typ}"><meta property="og:title" content="{t}"><meta property="og:description" content="{d}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE+img}"><meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" href="/rss.xml"><link rel="icon" href="data:,"><link rel="stylesheet" href="/style.css"><script type="application/ld+json">{j}</script></head><body>
<a class="skip" href="#c">Ir para o conteúdo</a><header><a class="logo" href="/"><img src="/img/logo-oficial.jpg" alt="NeuroFlow by Anvitec" style="height:auto;width:min(420px,90vw);object-fit:contain;border:0;border-radius:0;aspect-ratio:auto"><small style="display:block;color:#fff;text-align:right;width:min(420px,90vw);margin:auto">by Anvitec</small></a><div class="ed">NEUROFLOW DISCOVER<span>TECNOLOGIA • INTELIGÊNCIA • MERCADOS • INOVAÇÃO</span></div></header><nav aria-label="Seções"><a href="/">Início</a>{nav}<a href="/institucional/">Institucional</a><a href="/parcerias/">Parcerias</a></nav><main id="c">{body}</main>
<footer><p><b>NeuroFlow by Anvitec</b> · Anvitec Segurança Ltda.</p><p><a href="{P}">Conhecer a plataforma</a> <a href="/institucional/">Conhecer a arquitetura</a> <a href="/rss.xml">Acompanhar o desenvolvimento</a> <a href="/parcerias/">Falar sobre parcerias</a> <a href="/privacidade/">Privacidade</a> <a href="/expediente/">Expediente</a></p><p>Conteúdo informativo. Não é recomendação de investimento nem promessa de retorno.</p></footer></body></html>''')
def img(a,lazy=True):
    w,h=Image.open(D/a["image"].lstrip("/")).size
    small=f'/img/{a["slug"]}-600.webp'
    Image.open(D/a["image"].lstrip("/")).resize((600,round(600*h/w))).save(D/small.lstrip("/"))
    return f'<img src="{e(a["image"])}" srcset="{small} 600w, {e(a["image"])} {w}w" sizes="(max-width:700px) 100vw, 700px" width="{w}" height="{h}" alt="{e(a["alt"])}"'+(' loading="lazy">' if lazy else ' fetchpriority="high">')
def card(a): return f'<article>{img(a)}<a class="cat" href="/categoria/{a["category"]}/">{CATS[a["category"]]}</a><h3><a href="/artigos/{a["slug"]}/">{e(a["title"])}</a></h3><p>{e(a["subtitle"])}</p></article>'
def grid(l): return '<div class="grid">'+"".join(map(card,l))+'</div>' if l else '<p>Ainda não há artigos nesta seção.</p>'
MODS=[("📈","Quant","Análise quantitativa"),("♟️","Strategy Factory","Estratégias e backtest"),("⚗️","Validation Lab","Validação estatística"),("🛡️","Risk Intelligence","Risco e autorização"),("🖥️","Trading Center",""),("📊","Performance","")]
mods='<div class="mods">'+"".join(f'<div><i aria-hidden="true">{i}</i><h3>Neuro<b>Flow</b><br>{n}</h3>'+(f'<p>{d}</p>' if d else '')+'</div>' for i,n,d in MODS)+'</div><p class="demo">Versão de demonstração (DEMO v0.5): simulação com dados sintéticos.</p>'
inst=f'<section class="box"><h2>A plataforma por trás da revista</h2><p>O NeuroFlow by Anvitec é uma plataforma de inteligência quantitativa e algorítmica.</p>{mods}<a class="btn" href="{P}">Conhecer a plataforma</a></section>'
h=next((a for a in A if a.get("headline")),A[0] if A else None)
feat=[a for a in A if a.get("featured") and a is not h][:3]
top=f'<section class="hero">{img(h,False)}<div><h1><a href="/artigos/{h["slug"]}/">{e(h["title"])}</a></h1><p>{e(h["subtitle"])}</p></div></section>' if h else "<h1>NeuroFlow Discover</h1>"
page("/","NeuroFlow Discover | Tecnologia, inteligência e mercados","Conteúdo da Anvitec sobre inteligência artificial, análise quantitativa, risco e inovação.",top+"<h2>Em destaque</h2>"+grid(feat)+"<h2>Últimas publicações</h2>"+grid(A[:12])+inst)
for k,v in CATS.items(): page(f"/categoria/{k}/",f"{v} | NeuroFlow Discover",f"Artigos sobre {v} no NeuroFlow Discover.",f"<h1>{v}</h1>"+grid([a for a in A if a["category"]==k]),crumb=[(v,f"/categoria/{k}/")])
for a in A:
    u=f'/artigos/{a["slug"]}/';c=a["category"];mins=max(1,round(len(a["body"].split())/200))
    up=a.get("updated") or a["date"];br=lambda s:"/".join(s[:10].split("-")[::-1])
    rel=sorted([x for x in A if x is not a],key=lambda x:x["category"]!=c)[:3]
    body=f'''<article class="post"><p><a href="/">Início</a> / <a href="/categoria/{c}/">{CATS[c]}</a></p><h1>{e(a["title"])}</h1><p class="sub">{e(a["subtitle"])}</p><p>Por {e(a["author"])} · Publicado em {br(a["date"])} · Atualizado em {br(up)} · {mins} min de leitura</p>{img(a,False)}{markdown.markdown(a["body"])}<h2>Fontes e referências</h2>{markdown.markdown(a.get("refs",""))}
<p>Compartilhar: <a href="https://wa.me/?text={SITE+u}">WhatsApp</a> <a href="https://www.linkedin.com/sharing/share-offsite/?url={SITE+u}">LinkedIn</a> <a href="https://twitter.com/intent/tweet?url={SITE+u}">X</a></p></article><h2>Artigos relacionados</h2>{grid(rel)}{inst}'''
    page(u,a.get("seo_title") or a["title"],a.get("seo_description") or a["subtitle"],body,a["image"],[{"@type":"BlogPosting","headline":a["title"],"image":[SITE+a["image"]],"datePublished":iso(a["date"]),"dateModified":iso(up),"author":{"@type":"Organization" if a["author"]=="Redação Anvitec" else "Person","name":a["author"],"url":SITE+"/autores/redacao-anvitec/"},"publisher":{"@id":SITE+"/#org"},"mainEntityOfPage":SITE+u}],[(CATS[c],f"/categoria/{c}/"),(a["title"],u)],"article")
contact=f'<a class="btn" href="mailto:{e(MAIL)}">Entrar em contato</a>' if MAIL else "<p>O canal de contato institucional será publicado em breve.</p>"
page("/institucional/","Institucional | NeuroFlow Discover","Anvitec Segurança Ltda. e a visão do NeuroFlow.",f'<div class="post"><h1>Anvitec e NeuroFlow</h1><p>A Anvitec Segurança Ltda. desenvolve o NeuroFlow by Anvitec, plataforma de inteligência quantitativa e algorítmica.</p><h2>Visão tecnológica</h2><p>Unir dados, métodos quantitativos e controle de risco com transparência sobre limites.</p><h2>Arquitetura modular e desenvolvimento</h2><p>A modularidade orienta a evolução da plataforma. A demonstração apresenta o NeuroFlow Core e os módulos abaixo.</p>{mods}<h2>Integração institucional</h2><p>Integrações são possibilidades sujeitas a avaliação técnica, contratual e regulatória.</p><p><a href="{P}">Conhecer a plataforma</a></p><h2>Contato</h2>{contact}</div>',crumb=[("Institucional","/institucional/")])
page("/parcerias/","Parcerias | NeuroFlow Discover","Conversas com investidores, instituições financeiras e parceiros de tecnologia.",f'<div class="post"><h1>Parcerias</h1><p>Espaço para conversas com potenciais investidores, bancos, corretoras, cooperativas financeiras, fintechs e parceiros tecnológicos.</p><p>Podemos discutir avaliação técnica, projetos-piloto e integrações possíveis. Esta página não é oferta de investimento e não promete retorno financeiro.</p>{contact}</div>',crumb=[("Parcerias","/parcerias/")])
page("/autores/redacao-anvitec/","Redação Anvitec | NeuroFlow Discover","Equipe editorial da Anvitec Segurança Ltda.",'<div class="post"><h1>Redação Anvitec</h1><p>Equipe editorial da Anvitec Segurança Ltda.</p></div>',crumb=[("Redação Anvitec","/autores/redacao-anvitec/")])
page("/privacidade/","Privacidade | NeuroFlow Discover","Política de privacidade do NeuroFlow Discover.",'''<div class="post"><h1>Política de Privacidade</h1><p>Controladora: Anvitec Segurança Ltda., CNPJ 16.676.490/0001-80, Rua República do Iraque, 40, Jd. Oswaldo Cruz, São José dos Campos/SP. Contato: anvitecseguranca@gmail.com.</p><p>E-mails recebidos: nome, endereço de e-mail e conteúdo enviados voluntariamente. Finalidade: responder contatos, correções e propostas. Base legal: legítimo interesse para contatos/correções; procedimentos preliminares a contrato para parcerias. Guarda: 24 meses após encerramento, salvo obrigação legal.</p><p>Cloudflare registra dados técnicos de acesso e segurança. Painel usa cookie temporário de login (10 minutos) e token guardado no navegador. Serviços externos: Cloudflare, GitHub e jsDelivr, com possível transferência internacional.</p><p>Direitos LGPD: confirmação, acesso, correção, anonimização/eliminação quando cabível, portabilidade, informação sobre compartilhamento, revogação, oposição e petição à ANPD, pelo e-mail acima. Não vendemos dados.</p><p>Última atualização: 01/01/2027.</p></div>''',crumb=[("Privacidade","/privacidade/")])
page("/expediente/","Expediente | NeuroFlow Discover","Expediente do NeuroFlow Discover.",'''<div class="post"><h1>Expediente</h1><p>NeuroFlow Discover, publicação institucional da Anvitec Segurança Ltda., CNPJ 16.676.490/0001-80, Rua República do Iraque, 40, Jd. Oswaldo Cruz, São José dos Campos/SP.</p><p>Editor responsável: José Clovis de Barros. Redação Anvitec.</p><p>Correções: envie URL, trecho e fonte para anvitecseguranca@gmail.com.</p><p>Conteúdo educacional/institucional, sem promessa de resultado. Demonstração com dados sintéticos não representa operação real. Este conteúdo não constitui recomendação de investimento.</p></div>''',crumb=[("Expediente","/expediente/")])
urls=["/"+p.parent.relative_to(D).as_posix()+"/" for p in D.rglob("index.html") if p.parent!=D and p.parent.name!="admin"]+["/"]
(D/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{SITE+u}</loc></url>" for u in urls)+"</urlset>")
(D/"rss.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel><title>NeuroFlow Discover</title><link>{SITE}</link><description>Tecnologia, inteligência, mercados e inovação</description>'+"".join(f'<item><title>{e(a["title"])}</title><link>{SITE}/artigos/{a["slug"]}/</link><guid>{SITE}/artigos/{a["slug"]}/</guid><description>{e(a["subtitle"])}</description><pubDate>{dt.datetime.fromisoformat(a['date'][:16]).replace(tzinfo=dt.timezone(dt.timedelta(hours=-3))).strftime('%a, %d %b %Y %H:%M:%S -0300')}</pubDate><dc:creator>{e(a['author'])}</dc:creator></item>' for a in A)+"</channel></rss>")
(D/"robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /admin/\nSitemap: {SITE}/sitemap.xml\n")
(D/"404.html").write_text('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex"><title>Página não encontrada</title><p>Página não encontrada. <a href="/">Voltar ao início</a>')
S=lambda n,l,w="string",**k:dict(name=n,label=l,widget=w,**k)
cfg={"backend":{"name":"github","repo":REPO,"branch":"main","base_url":SITE,"auth_endpoint":"api/auth"},"locale":"pt","media_folder":"static/img","public_folder":"/img","collections":[
{"name":"artigos","label":"Artigos","folder":"content/articles","create":True,"format":"json","fields":[S("title","Título"),S("subtitle","Subtítulo"),S("category","Categoria","select",options=[{"label":v,"value":k} for k,v in CATS.items()]),S("author","Autor","relation",collection="autores",search_fields=["name"],value_field="name"),S("date","Publicar em (horário de Brasília)","datetime",format="YYYY-MM-DDTHH:mm"),S("updated","Atualizado em","datetime",format="YYYY-MM-DDTHH:mm",required=False),S("draft","Rascunho","boolean",default=True),S("featured","Destaque","boolean",default=False),S("headline","Manchete principal","boolean",default=False),S("image","Imagem (mín. 1200 px de largura)","image"),S("alt","Texto alternativo"),S("seo_title","Título SEO",required=False),S("seo_description","Descrição SEO","text",required=False),S("body","Texto","markdown"),S("refs","Fontes","markdown")]},
{"name":"autores","label":"Autores","folder":"content/authors","create":True,"format":"json","identifier_field":"name","fields":[S("name","Nome"),S("bio","Biografia","text")]},
{"name":"config","label":"Configuração","files":[{"name":"site","label":"Contato","file":"content/site.json","fields":[S("email","E-mail público",required=False)]}]}]}
(D/"admin/config.yml").write_text(json.dumps(cfg,ensure_ascii=False))
print(len(A),"artigos gerados")
