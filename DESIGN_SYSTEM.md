# Longevity RegenMD — design system

Version 3.0 · revision 05 · 30 December 2026

The new editorial/Blueprint standard is documented in [the full English brand guide](dist/design-system/brand.md), [the interactive Design System](https://longevityregenmd.fr/design-system/) and [tokens](design-system/tokens.json). It applies to all new thematic illustrations, including flowers. Only the English SUBJECT changes in the preserved 23-section master prompt; artwork must be contextually relevant. No changes to the clinical website are approved by this documentation release. The original digital implementation contract is retained below until a separately approved migration.

# Longevity RegenMD — design system

Version 1.0 · extracted from the existing approved interface (December 2026).
This is a living, AI-readable contract, not a visual redesign. The production CSS is authoritative.

## Identity
- Editorial, clinical, calm and restrained. Warm ivory background, deep forest-green ink, muted sage details.
- No invented logos, ornamental badges, gradients or exaggerated treatment claims.
- Use the existing logo, normalized physician portraits and hero/video assets in `dist/assets/`.
- Use the portrait treatment already implemented, without altering physician likenesses.

## Foundations
| Role | Value |
|---|---|
| Main background | #f9f8f3 |
| Primary ink | #283e39 |
| Muted ink | #65716a |
| Primary green | #334e44 |
| Accent sage | #657d66 |
| Soft section | #eceee5 |
| Rule | #d6d9cf |
| Heading family | Red Hat Display, Arial, sans-serif |
| Body family | Red Hat Text, Arial, sans-serif |
| Body size/line-height | 15px / 1.65 |
| H1 | clamp(66px, 6.3vw, 100px); weight 400; -3px tracking |
| H2 | clamp(40px, 4.1vw, 64px); weight 400; -1.5px tracking |
| H3 | 30px; weight 400; -.6px tracking |
| Eyebrow | 10px, uppercase, 2px tracking, weight 600 |

Desktop sections: 100px × 6.5%; medium screens 75px × 5%; mobile 65px × 7%. Desktop header 100px, mobile 80px. Breakpoints: 1100px and 760px, plus desktop wide-screen rule at 1500px. Layout depends on whitespace, fine rules and typography instead of shadows or rounded containers.

## Component contract

| Component | Existing classes | Behavior |
|---|---|---|
| Navigation | site-header, brand, menu, nav, header-actions, language-switch | Desktop horizontal; mobile disclosure; active language announced |
| Hero | hero, hero-video, hero-background, hero-shade, hero-copy, hero-motion | Background video with poster, pause/play and reduced-motion handling |
| Section | section, section-heading, split, eyebrow | Editorial hierarchy, responsive columns |
| Buttons and links | button, text-link | Dark green CTA or understated text link; visible focus |
| Physician card | physician, physician-actions, physician-instagram | Three desktop columns, single mobile column; accessible social links |
| Program | programs, program-grid, program | Two-column editorial grid, native details |
| Journal | articles-grid, article-card, filters | Three desktop columns, one mobile column; filters preserve author/category keys |
| Author profile | shell, author-head, author-head__photo, prose, author-faq | Profile, articles and FAQ, in that order |
| FAQ | faq, author-faq, details, summary | Accessible native accordion, plus indicator; doctor copy retained |
| Footer | footer-top, footer-links, footer-bottom | Shared contact/navigation and legal information |

See `design-system/components.md` for implementation examples and `design-system/tokens.json` for machine-readable values.

## Accessibility and behavior
Use semantic HTML, headings in reading order, keyboard-accessible disclosure buttons, visible focus states, meaningful image alt text, labels for icon-only Instagram links, and reduced-motion preferences. Maintain the current responsive layout and avoid adding dependencies simply to recreate existing behavior. Test at 375px, 768px and 1440px.

## CSS precedence
`dist/style.css` is the main stylesheet. Article and author pages also load `dist/assets/legacy.css` before it, then `dist/legacy-fix.css` after it. Legacy dark defaults are overridden by the current light interface. Do not introduce new copies of existing CSS or edit the legacy layer without testing article and author pages.

## Content and language
French is the primary language on longevityregenmd.fr; English uses /en/. Maintain equivalent navigation and UI between locales. Some French article wrappers intentionally retain English article bodies, labelled as original-language material. Preserve Hassan Bennani's supplied FAQ answers verbatim; do not append clinical commentary to them. Other medical content requires clinical review before launch. Do not claim that an unpublished article or disabled contact form is functional.

## Working with AI
Read AGENTS.md first. Reuse established component classes and tokens. Extract from existing pages instead of improvising a new aesthetic. Any refactor must maintain layout, content, accessibility, metadata, and navigation across both languages.
