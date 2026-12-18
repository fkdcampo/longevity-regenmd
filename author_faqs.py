"""Render author-specific, source-linked FAQs into existing author profile pages."""
from pathlib import Path
import json, re
from html import escape
ROOT=Path(__file__).parent
def render():
    data=json.loads((ROOT/'author-faqs.json').read_text())
    for slug,items in data.items():
        entries=[]
        for item in items:
            q=escape(item['question'],quote=True)
            a=escape(item['answer'])
            clinical=f'<p class="faq-context">{escape(item['clinical_context'])}</p>' if item.get('clinical_context') else ''
            links=' · '.join(f'<a href="{escape(url,quote=True)}"{(" target=\"_blank\" rel=\"noopener noreferrer\"" if url.startswith("https://") else "")}>{escape(label)}</a>' for label,url in item['sources'])
            source_html=f'<p class="faq-sources">{links}</p>' if links else ''
            entries.append(f'<details><summary><h3>{q}</h3><span aria-hidden="true">+</span></summary><p>{a}</p>{clinical}{source_html}</details>')
        faq='<section class="faq author-faq" id="questions-and-answers" aria-labelledby="author-faq-title"><div class="author-faq-heading"><p class="eyebrow">Questions &amp; answers</p><h2 id="author-faq-title">Your questions,<br><em>considered.</em></h2></div><div class="author-faq-list">'+''.join(entries)+'</div></section>'
        file=ROOT/'source-pages'/'authors'/slug/'index.html'
        raw=file.read_text()
        raw=re.sub(r'<section class="faq author-faq".*?</section>','',raw,flags=re.S)
        assert raw.count('</main>')==1
        file.write_text(raw.replace('</main>',faq+'</main>',1))
if __name__=='__main__':
    render()
