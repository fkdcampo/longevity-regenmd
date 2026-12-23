"""Package the preserved preview pages for a French-first static Hostinger deploy."""
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit
from lxml import html, etree
import os, re
ROOT=Path(__file__).resolve().parent
SOURCE=ROOT/'source-pages'
DIST=ROOT/'dist'
ORIGIN=os.environ.get('SITE_ORIGIN','https://longevityregenmd.fr').rstrip('/')
PREVIEW='https://longevity-regenmd-review.francisco257300.chatgpt.site'
pages=list(SOURCE.rglob('index.html'))
routes={'/'+str(p.parent.relative_to(SOURCE)).strip('.') .strip('/')+'/' for p in pages}
routes.discard('//');routes.add('/')
def mapped(url,lang,explicit=False):
    u=urlsplit(url)
    if (u.scheme or u.netloc) and not url.startswith(PREVIEW+'/'):return url
    path=u.path
    if not path.startswith('/') or path.startswith('//'):return url
    key=path.rstrip('/')+'/'
    if key not in routes:return url.replace(PREVIEW,ORIGIN)
    if explicit:
        if key.startswith('/fr/'):dest=key[3:]
        else:dest='/en'+key
    elif lang=='fr':
        dest=key[3:] if key.startswith('/fr/') else key
    else:dest='/en'+key
    return (ORIGIN if u.netloc else '')+dest+('?' + u.query if u.query else '')+('#'+u.fragment if u.fragment else '')
for p in pages:
    rel=p.relative_to(SOURCE)
    fr=rel.parts[0]=='fr';lang='fr' if fr else 'en'
    body=html.document_fromstring(p.read_text())
    for node in body.xpath('//*[@href]'):
        old=node.get('href')
        explicit=node.get('hreflang') is not None or node.get('rel')=='canonical'
        node.set('href',mapped(old,lang,explicit))
        if node.get('hreflang')=='x-default':
            path=rel.parent.as_posix().removeprefix('fr/').strip('.')
            if path=='fr':path=''
            node.set('href',ORIGIN+'/'+(path+'/' if path else ''))
    for node in body.xpath('//*[@content]'):
        old=node.get('content')
        if old.startswith(PREVIEW+'/'):
            node.set('content',mapped(old,lang,True))
    # Structured data in duplicate French wrappers describes English articles.
    for node in body.xpath('//script[@type="application/ld+json"]'):
        if node.text:
            node.text=re.sub(re.escape(PREVIEW)+r'[^"\s]*',lambda m:mapped(m.group(),lang,True),node.text)
    dest=DIST/(Path(*rel.parts[1:]) if fr else Path('en')/rel)
    dest.parent.mkdir(parents=True,exist_ok=True)
    for sheet in body.xpath('//link[@href="/style.css"]'):
        sheet.set('href','/style.css?v='+__import__('hashlib').sha256((DIST/'style.css').read_bytes()).hexdigest()[:10])
    dest.write_bytes(etree.tostring(body,method='html',encoding='UTF-8',doctype='<!doctype html>'))
print(f'Published {len(pages)} pages; French /, English /en/.')
