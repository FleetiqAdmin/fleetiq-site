"""Generate the public GitHub Pages tree from curated translations and the canonical manuals."""
from pathlib import Path
from html import escape
from roadtest import examples, labels
import json, re, shutil, xml.etree.ElementTree as ET
source=Path(__file__).resolve().parent
site=source.parent
langs={'ro':'Română','en':'English','de':'Deutsch','fr':'Français','it':'Italiano','es':'Español'}
base='/fleetiq-site/'
origin='https://fleetiqadmin.github.io'+base
docs=('free','pro','business','guardian')
notes=json.loads((source/'notices.json').read_text())
copy={l:json.loads((source/'content'/(l+'.json')).read_text()) for l in langs}
pages=('home','features','guardian','tests','editions','help','contact','privacy','terms')+tuple('manual-'+k for k in docs)+('terms-free','terms-pro','terms-business')
e=lambda t:escape(t,quote=True)
def route(l,k):return l+'/' + ('' if k=='home' else k+'.html')
def url(l,k):return base+route(l,k)
def link(l,k,label,cls=''):return f'<a class="{cls}" href="{url(l,k)}">{e(label)}</a>'
def details_list(rows):return '<div class="coverage">'+''.join(f'<article><h3>{e(h)}</h3><p>{e(p)}</p></article>' for h,p in rows)+'</div>'
def img(name,w,h,alt=''):return f'<img src="{base}assets/{name}" width="{w}" height="{h}" alt="{e(alt)}" loading="lazy" decoding="async">'
def symbol(i):
 paths=['<path d="m3 15 1-5 3-4h10l3 4 1 5v3h-2v-2H5v2H3zm2-5h14m-12 3h1m8 0h1"/>','<path d="M3 16a9 9 0 1 1 18 0v2H3zm9-2 4-5"/>','<path d="M8 3v4m8-4v4M3 9h18M4 5h16v16H4zm4 9 3 3 5-6"/>','<path d="M5 3h9l5 5v13H5zm9 0v6h5M8 13h8m-8 4h6"/>','<path d="M3 8h18v12H3zm1-1 13-4 2 4m-2 7h3"/>','<path d="M6 3h9v17H6zm1 7h7m1 2h2l2 2v3c0 2 2 2 2 0V9l-3-3M4 21h13"/>','<path d="M5 17h14l-2-3V9a5 5 0 0 0-10 0v5zm5 3h4"/>','<path d="M4 20V4m0 16h16M8 16v-4m4 4V8m4 8v-6"/>']
 return '<span class="symbol" aria-hidden="true"><svg viewBox="0 0 24 24">'+paths[i%len(paths)]+'</svg></span>'
def feature_rows(rows):return '<div class="features">'+''.join(f'<article class="fitem">{symbol(i)}<h3>{e(h)}</h3><p>{e(p)}</p></article>' for i,(h,p) in enumerate(rows))+'</div>'
def cards(rows):return '<div class="editiongrid">'+''.join(f'<article class="edition {"pro" if i==1 else ""}"><h3>{e(h)}</h3><p>{e(p)}</p></article>' for i,(h,p) in enumerate(rows))+'</div>'
def sec(body,cls=''):return f'<section class="section {cls}"><div class="wrap">{body}</div></section>'
def head(h,right=''):return f'<div class="sectionhead"><h2>{e(h)}</h2>{right}</div>'
def intro(h,p):return '<header class="intro"><div class="wrap"><h1>'+e(h)+'</h1><p>'+e(p)+'</p></div></header>'
def brand(l):return '<a class="brand" href="'+url(l,'home')+'" aria-label="'+e(copy[l]['ui']['homeLink'])+'"><img src="'+base+'assets/brand-mark.webp" alt="" width="40" height="40"><span class="wordmark">FLEETIQ</span></a>'
def manuals(l,key):
 f=source/'manuals'/l/(key+'.md')
 parts=re.split(r'(?m)^## ',f.read_text().strip()); title=parts[0].strip().removeprefix('# ')
 return title,[p.strip().split('\n',1) for p in parts[1:]]
def reading(l,title,desc,rows,toc=True):
 ui=copy[l]['ui']; nav=''
 if toc:nav='<details class="toc" open><summary>'+e(ui['contents'])+'</summary><ol>'+''.join(f'<li><a href="#c{i}">{e(h)}</a></li>' for i,(h,p) in enumerate(rows,1))+'</ol></details>'
 return intro(title,desc)+'<div class="section wrap"><div class="reading">'+nav+''.join(f'<section id="c{i}"><h2>{e(h)}</h2>'+''.join('<p>'+e(x.strip())+'</p>' for x in p.strip().split('\n\n') if x.strip())+'</section>' for i,(h,p) in enumerate(rows,1))+'</div></div>'
def bookcards(l):
 d=copy[l];return '<div class="guidecards">'+''.join('<article><h3>'+link(l,'manual-'+k,h)+'</h3><p>'+e(p)+'</p></article>' for k,(h,p) in d['help']['manuals'].items())+'</div>'
def gallery(l, keys):
 from struct import unpack
 records=json.loads((source/'screens.json').read_text()).get(l,{})
 photos=[]
 for key in keys:
  if key not in records:continue
  name=records[key]
  expected=f'{l}-{key}.png'
  if name!=expected:raise ValueError('Unexpected approved screenshot name')
  data=(site/'assets'/'screens'/name).read_bytes()
  if data[:8]!=b'\x89PNG\r\n\x1a\n' or data[12:16]!=b'IHDR':raise ValueError('Expected an actual PNG screenshot')
  w,h=unpack('>II',data[16:24])
  if min(w,h)<320 or max(w,h)>8000:raise ValueError('Unexpected screenshot dimensions')
  photos.append('<figure>'+img('screens/'+name,w,h,copy[l]['screens'][key])+'<figcaption>'+e(copy[l]['screens'][key])+'</figcaption></figure>')
 return sec(head(copy[l]['ui']['screens'])+'<div class="screens">'+''.join(photos)+'</div>') if photos else ''
def body(l,k):
 d=copy[l];n=d['nav'];u=d['ui'];h=d['home']
 if k=='home':
  hero='<section class="hero"><picture><source media="(max-width: 700px)" srcset="'+base+'assets/hero-road-small.webp"><img src="'+base+'assets/hero-road.webp" width="1600" height="900" alt="" fetchpriority="high"></picture><div class="wrap"><span class="status">'+e(u['android'])+' · '+e(u['status'])+'</span><h1>'+e(h['headline'])+'</h1><p>'+e(h['intro'])+'</p><div class="actions">'+link(l,'features',u['viewFeatures'],'button')+link(l,'guardian',u['viewGuardian'],'button secondary')+'</div></div></section>'
  feats=sec(head(h['featuresTitle'],link(l,'features',n['features'],'inline-link'))+feature_rows([d['features']['items'][i] for i in [0,2,3]]))
  guardian=sec('<div class="split"><div><h2>'+e(h['guardianTitle'])+'</h2><p>'+e(h['guardianBody'])+'</p>'+link(l,'guardian',u['viewGuardian'],'button')+'</div>'+img('guardian-connector.webp',960,600)+'</div>','dark')
  return hero+feats+guardian+sec(head(h['editionsTitle'],link(l,'editions',u['compare'],'inline-link'))+cards(d['editions']['cards']))+sec('<div class="split"><h2>'+e(h['helpTitle'])+'</h2><div><p>'+e(h['helpBody'])+'</p>'+link(l,'help',n['help'],'inline-link')+'</div></div>','guideband')
 if k=='features':return intro(d[k]['headline'],d[k]['intro'])+'<div class="section wrap">'+feature_rows(d[k]['items'])+'<div class="subnav">'+link(l,'manual-free',d['help']['manuals']['free'][0])+link(l,'editions',u['compare'])+'</div></div>'+gallery(l,('overview','vehicle','service'))
 if k=='tests':return intro('FLEETIQ Guardian — '+labels[l]['title'],labels[l]['intro'])+examples(l,base)
 if k=='guardian':
  g=d[k];return intro(g['headline'],g['intro'])+'<div class="wrap subnav">'+link(l,'tests',labels[l]['open']+' →')+'</div>'+'<div class="section wrap">'+details_list(g['items'])+'</div>'+sec(head(g['interpretTitle'])+cards(g['interpret']),'guideband')+sec(link(l,'manual-guardian',d['help']['manuals']['guardian'][0],'button'))+gallery(l,('live','check','performance'))
 if k=='editions':
  g=d[k]; ed=['Personal Free','Personal Pro','Business'];rows=''.join('<tr><th scope="row">'+e(a)+'</th>'+''.join(f'<td data-edition="{edition}">{e(v)}</td>' for edition,v in zip(ed,vals))+'</tr>' for a,*vals in g['rows'])
  return intro(g['headline'],g['intro'])+'<div class="section wrap">'+cards(g['cards'])+'</div>'+sec('<div class="tablebox"><table><caption>'+e(g['tableTitle'])+'</caption><thead><tr>'+''.join('<th scope="col">'+e(t)+'</th>' for t in [u['feature']]+ed)+'</tr></thead><tbody>'+rows+'</tbody></table></div><p class="notice">'+e(g['billing'])+'</p><div class="subnav">'+''.join(link(l,'manual-'+x,d['help']['manuals'][x][0]) for x in ('free','pro','business'))+'</div>','rule')
 if k=='help':
  g=d[k];return intro(g['headline'],g['intro'])+'<div class="section wrap">'+bookcards(l)+'<div class="subnav">'+link(l,'privacy',n['privacy'])+link(l,'terms',n['terms'])+'</div></div>'
 if k=='contact':
  g=d[k];return intro(g['headline'],g['intro'])+'<div class="section wrap"><a class="contactmail mailblock" href="mailto:fleetiq.office@gmail.com">fleetiq.office@gmail.com</a></div>'+sec(details_list([(g['supportTitle'],g['support']),(g['businessTitle'],g['business'])]),'rule')
 if k.startswith('manual-'):
  key=k[7:];title,rows=manuals(l,key);return reading(l,title,d['help']['manuals'][key][1],rows)+(examples(l,base,True) if key=='guardian' else '')
 if k=='terms':
  g=d['legal'];return intro(g['termsTitle'],g['preview'])+'<div class="section wrap"><div class="guidecards">'+''.join('<article><h2>'+link(l,'terms-'+x,u['terms'+x.capitalize()])+'</h2></article>' for x in ['free','pro','business'])+'</div></div>'
 if k in notes[l]:
  a=notes[l][k]
  if k=='privacy':return reading(l,a['title'],a['description'],a['sections'],False)
  return intro(a['title'],a['description'])+sec('<div class="subnav">'+link(l,'editions',u['compare'])+link(l,'contact',n['contact'])+'</div>')
 return intro(d['notFound']['headline'],d['notFound']['intro'])+sec(link(l,'home',u['back'],'button'))
def chart(l,k):
 d=copy[l]
 if k=='tests':return [labels[l]['title']+' | FLEETIQ Guardian',labels[l]['intro']]
 if k in d['seo']:return d['seo'][k]
 if k.startswith('manual-'):
  h,t=d['help']['manuals'][k[7:]];return [h+' | FLEETIQ',t]
 return [notes[l][k]['title']+' | FLEETIQ',notes[l][k]['description']]
def layout(l,k,entry=False,relpath=None):
 d=copy[l];nav=d['nav'];ui=d['ui'];title,desc=chart(l,k);rp='404.html' if k=='notFound' else route(l,k)
 alt=lambda loc:origin+(loc+'/404.html' if k=='notFound' else route(loc,k))
 attrs=' data-entry="home"' if entry else ''
 hd='<!doctype html><html lang="'+l+'"'+attrs+'><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="project-base" content="'+base+'"><title>'+e(title)+'</title><meta name="description" content="'+e(desc)+'"><link rel="canonical" href="'+alt(l)+'">'
 hd+=''.join('<link rel="alternate" hreflang="'+x+'" href="'+alt(x)+'">' for x in langs)+'<link rel="alternate" hreflang="x-default" href="'+alt('ro')+'">'
 hd+='<meta property="og:type" content="website"><meta property="og:site_name" content="FLEETIQ"><meta property="og:locale" content="'+{'ro':'ro_RO','en':'en_GB','de':'de_DE','fr':'fr_FR','it':'it_IT','es':'es_ES'}[l]+'"><meta property="og:title" content="'+e(title)+'"><meta property="og:description" content="'+e(desc)+'"><meta property="og:url" content="'+alt(l)+'"><meta property="og:image" content="'+origin+'assets/share.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#071f27">'
 if k=='notFound':hd+='<meta name="robots" content="noindex">'
 hd+='<link rel="icon" type="image/png" href="'+base+'favicon.png"><link rel="stylesheet" href="'+base+'style.css"><script defer src="'+base+'script.js"></script></head><body>'
 if k in ('tests','manual-guardian'):
  hd=hd.replace('</head>',f'<link rel="stylesheet" href="{base}assets/roadtest.css"><script defer src="{base}assets/roadtest.js"></script></head>')
 navlinks=''.join('<a href="'+url(l,key)+'"'+(' aria-current="page"' if k==key else '')+'>'+e(nav[key])+'</a>' for key in ('features','guardian','editions','help','contact'))
 langlinks=''.join(f'<a href="{base}{(x+"/404.html") if k=="notFound" else route(x,k)}" lang="{x}" hreflang="{x}" data-lang="{x}"'+(' aria-current="true"' if l==x else '')+'>'+e(label)+'</a>' for x,label in langs.items())
 header='<a class="skip" href="#main">'+e(ui['skip'])+'</a><header class="site-head"><div class="bar wrap">'+brand(l)+'<nav class="links" aria-label="'+e(ui['mainNav'])+'">'+navlinks+'</nav><details class="mobile-menu"><summary>'+e(ui['menu'])+'</summary><nav class="mobilenav" aria-label="'+e(ui['mainNav'])+'">'+navlinks+'</nav></details><details class="language"><summary aria-label="'+e(ui['language'])+' · '+e(langs[l])+'">'+l.upper()+'</summary><div class="langlist">'+langlinks+'</div></details></div></header>'
 foot='<footer class="site-foot"><div class="wrap footrow">'+brand(l)+'<nav class="footlinks" aria-label="'+e(ui['footerNav'])+'">'+''.join(link(l,x,nav[x]) for x in ('help','privacy','terms','contact'))+'</nav></div></footer>'
 content=body(l,k)
 if k=='home':
  content=content.replace('<section class="hero">','<section class="hero" id="top">',1).replace('<section class="section ">','<section class="section" id="features">',1).replace('<section class="section dark">','<section class="section dark" id="guardian">',1).replace('<section class="section ">','<section class="section" id="plans">',1)
  foot=foot.replace('<footer ', '<footer id="contact" ',1)
 return hd+header+'<main id="main" tabindex="-1">'+content+'</main>'+foot+'</body></html>\n'
for l in langs:
 langdir=site/l;langdir.mkdir(parents=True,exist_ok=True)
 for k in (*pages,'notFound'):
  (langdir/('index.html' if k=='home' else '404.html' if k=='notFound' else k+'.html')).write_text(layout(l,k))
 # Existing proposal's public guide link shapes continue to resolve, including fragment IDs.
 gd=site/'guide'/l;gd.mkdir(parents=True,exist_ok=True)
 for s in (*docs,'terms-free','terms-pro','terms-business','privacy','index'):
  key='manual-'+s if s in docs else 'help' if s=='index' else s
  (gd/(s+'.html')).write_text(layout(l,key))
for f,k in [('index.html','home'),('privacy.html','privacy'),('terms.html','terms'),('404.html','notFound')]:
 (site/f).write_text(layout('ro',k,entry=f=='index.html'))
tree=ET.Element('urlset',xmlns='http://www.sitemaps.org/schemas/sitemap/0.9')
for l in langs:
 for k in pages:ET.SubElement(ET.SubElement(tree,'url'),'loc').text=origin+route(l,k)
ET.ElementTree(tree).write(site/'sitemap.xml',encoding='utf-8',xml_declaration=True)
(site/'robots.txt').write_text('User-agent: *\nAllow: /fleetiq-site/\nSitemap: '+origin+'sitemap.xml\n')
(site/'.nojekyll').touch()
print('Generated',len(list(site.rglob('*.html'))),'static HTML files')
