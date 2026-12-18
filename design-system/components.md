# Reusable markup patterns
These snippets use the actual existing production CSS and HTML conventions. They are examples, not new runtime components.

## Editorial section
```html
<section class="section split">
  <div><p class="eyebrow">[Section label]</p><h2>[Heading]</h2></div>
  <div><p class="large">[Introductory text]</p><a class="text-link" href="/articles/">[Read more]</a></div>
</section>
```

## Primary action
```html
<a class="button" href="/#contact">[Action] <span aria-hidden="true">↗</span></a>
```

## Physician
Use the existing card structure in source-pages/index.html and its exact portrait and social-link styling. For profile layout use source-pages/authors/hassan-bennani/index.html. Instagram icon links must retain descriptive aria-label, target="_blank" and rel="noopener noreferrer".

## FAQ
```html
<section class="faq author-faq" id="questions-and-answers" aria-labelledby="author-faq-title">
  <div class="author-faq-heading">
    <p class="eyebrow">Questions &amp; answers</p>
    <h2 id="author-faq-title">Your questions,<br><em>considered.</em></h2>
  </div>
  <div class="author-faq-list">
    <details><summary><h3>[Question]</h3><span aria-hidden="true">+</span></summary><p>[Answer]</p></details>
  </div>
</section>
```

## Journal card, header, footer and language switch
Use the live markup in source-pages/articles/index.html, source-pages/index.html and source-pages/fr/index.html. Preserve the journal filter data-author and data-category attributes. The publish.py packaging step remaps links to French-first production routes.
