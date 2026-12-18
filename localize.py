"""Generate the French output from shared English templates + translation catalogue.
The medical article body is left in the original language. Run after updating English templates.
"""
from pathlib import Path
from lxml import html, etree
import json, re, os, copy
from urllib.parse import urlsplit, quote
root=Path(__file__).parent
dist=root/'source-pages'
catalog=json.loads((root/'locales/fr.json').read_text())
excerpts=json.loads((root/'locales/article-excerpts-fr.json').read_text())
origin=os.environ.get('SITE_ORIGIN','https://longevity-regenmd-review.francisco257300.chatgpt.site').rstrip('/')
fr_origin=os.environ.get('FR_ORIGIN',origin).rstrip('/')
en_origin=os.environ.get('EN_ORIGIN',origin).rstrip('/')
pages=[p for p in sorted(dist.rglob('index.html')) if p.relative_to(dist).parts[0]!='fr']
paths={'/'+str(p.relative_to(dist).parent).replace('.','').strip('/')+'/' if p.parent!=dist else '/' for p in pages}
def url(p):
 return '/' if p.parent==dist else '/'+p.parent.relative_to(dist).as_posix()+'/'
def langurl(path,lang,absolute=False):
 base=fr_origin if lang=='fr' else en_origin
 prefix='/fr' if lang=='fr' and fr_origin==en_origin else ''
 # French pages are generated under /fr irrespective of domain; point custom domain to /fr
 if lang=='fr': prefix='/fr'
 return (base if absolute or fr_origin!=en_origin else '')+prefix+path
def tr(t):
 if not t:return t
 s=t.strip()
 return t.replace(s,catalog[s],1) if s in catalog else t
def el(tag,**attrs):return etree.Element(tag,**attrs)
def remove_nodes(d,xp):
 for x in d.xpath(xp):x.getparent().remove(x)
def decorate(d,path,lang,article):
 remove_nodes(d,'//*[@data-i18n-switch or @data-i18n-meta or @data-i18n-note]')
 d.getroot().set('lang',lang)
 head=d.find('.//head')
 if not article:
  for l in ('en','fr'):
   head.append(el('link',rel='alternate',hreflang=l,href=langurl(path,l,True),**{'data-i18n-meta':'1'}))
  head.append(el('link',rel='alternate',hreflang='x-default',href=langurl(path,'en',True),**{'data-i18n-meta':'1'}))
  head.append(el('link',rel='canonical',href=langurl(path,lang,True),**{'data-i18n-meta':'1'}))
 elif lang=='fr':head.append(el('link',rel='canonical',href=langurl(path,'en',True),**{'data-i18n-meta':'1'}))
 hdr=d.xpath('//header[contains(concat(" ",@class," ")," site-header ")]')[0]
 sw=el('div',**{'class':'language-switch','data-i18n-switch':'1','role':'group','aria-label':'Langue' if lang=='fr' else 'Language'})
 for l,flag,label in [('en','🇬🇧','English'),('fr','🇫🇷','Français')]:
  a=el('a',href=langurl(path,l),hreflang=l,lang=l,title=label,**{'aria-label':label})
  if l==lang:a.set('aria-current','page')
  icon=el('span',**{'aria-hidden':'true'});icon.text=flag;a.append(icon);icon.tail=' '+l.upper();sw.append(a)
 hdr.append(sw)
def french(d,path,article):
 stop='[contains(concat(" ",normalize-space(@class)," ")," article-card ") or contains(concat(" ",normalize-space(@class)," ")," entry ")]'
 exclude='not(ancestor::script or ancestor::style or ancestor::*'+stop+')'
 if article:exclude+=' and not(ancestor::main or ancestor::article or ancestor::title)'
 for x in d.xpath('//text()['+exclude+']'):
  p=x.getparent()
  if x.is_text:p.text=tr(str(x))
  elif x.is_tail:p.tail=tr(str(x))
 for e in d.xpath('//*'):
  for a in ('aria-label','alt','placeholder','title','data-interest'):
   v=e.get(a)
   if v:
    extra={'Main navigation':'Navigation principale','Longevity RegenMD home':'Accueil Longevity RegenMD','Pause background video':'Mettre la vidéo en pause','Search by topic or title':'Rechercher par sujet ou titre','In-person care':'Soins en présentiel'}
    e.set(a,extra.get(v,catalog.get(v,v)).replace(' on Instagram (opens in a new tab)',' sur Instagram (nouvel onglet)'))
  if e.tag=='a':
   href=e.get('href','')
   if href.startswith('/') and not href.startswith('//'):
    u=urlsplit(href); p=u.path.rstrip('/')+'/'
    if p in paths:e.set('href',langurl(p,'fr')+('#'+u.fragment if u.fragment else '')+('?' + u.query if u.query else ''))
   elif href.startswith('https://wa.me/'):
    e.set('href',href.split('?')[0]+'?text='+quote('Bonjour ! Je souhaite en savoir plus sur les consultations de Longevity RegenMD.'))
 for e in d.xpath('//select[@id="category-filter"]/option'):
  # preserve filtering key while translating label
  txt=e.text or ''
  for en,fr in catalog.items():
   if fr==txt:e.set('value',en);break
 for e in d.xpath('//*'+stop):
  e.set('lang','en')
  if not article:
   for q in e.xpath('.//p[contains(@class,"excerpt")] | ./p[not(@class)]'):
    t=q.text_content().strip()
    if t in excerpts:
     for child in list(q):q.remove(child)
     q.text=excerpts[t];q.set('lang','fr')
 for e in d.xpath('//meta[@name="description" or @property="og:description" or @property="og:title" or @name="twitter:title" or @property="og:image:alt"]'):
  val=e.get('content','')
  if not article:
   val=catalog.get(val,val)
   if val.startswith('Explore physician-led'):val='Découvrez les consultations médicales de longévité, les soins régénératifs et intégratifs et le suivi personnalisé avec Longevity RegenMD.'
   if val=='Longevity, for the life you love.':val='La longévité, pour la vie que vous aimez.'
   if val=='Physician-led longevity care.':val='Soins de longévité encadrés par des médecins.'
   e.set('content',val)
 for e in d.xpath('//meta[@property="og:url"]'):e.set('content',langurl(path,'fr',True))
 if article:
  main=d.xpath('//main')
  if main:
   for m in main:m.set('lang','en')
   note=el('p',**{'class':'original-language-note','data-i18n-note':'1'});note.text='Article disponible dans sa langue originale : anglais.'
   m=main[0];m.addprevious(note)
 elif path=='/articles/':
  note=el('p',**{'class':'fine','data-i18n-note':'1'});note.text='Les articles médicaux sont proposés dans leur langue originale : anglais.'
  d.xpath('//div[contains(@class,"articles-grid")]')[0].addprevious(note)
 return d
for p in pages:
 path=url(p);article=path not in ('/','/articles/','/authors/') and not path.startswith('/authors/')
 src=p.read_text()
 d=html.document_fromstring(src)
 remove_nodes(d,'//*[@data-i18n-switch or @data-i18n-meta or @data-i18n-note]')
 en=etree.ElementTree(copy.deepcopy(d))
 fr=etree.ElementTree(copy.deepcopy(d))
 decorate(en,path,'en',article)
 decorate(french(fr,path,article),path,'fr',article)
 dest=dist/'fr'/p.relative_to(dist);dest.parent.mkdir(parents=True,exist_ok=True)
 for tree,file in [(en,p),(fr,dest)]:
  file.write_bytes(etree.tostring(tree,method='html',encoding='UTF-8',doctype='<!doctype html>'))
print(f'Generated {len(pages)} French routes from common templates.')
