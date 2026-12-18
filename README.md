# Longevity RegenMD

Static bilingual website migrated from ChatGPT Sites, preserving the existing approved interface.

## Deploy on Hostinger
Publish the contents of **dist/** to the document root for **longevityregenmd.fr**. Branch: **main**. No Node.js runtime or server application is needed. The committed output is already built. Configure Hostinger auto-deploy on commits to main, with the website root mapped to dist/. Preserve existing DNS and email configuration.

- French: https://longevityregenmd.fr/
- English: https://longevityregenmd.fr/en/

Source pages are in source-pages/ (English root; French child fr/), and locale catalogues in locales/. The reviewed French UI is present; complete medical articles remain in English. Assets and CSS are in dist/. Run `python publish.py` after source-page edits; install lxml if not present. Run `python localize.py` to regenerate French from the English source and translation catalogues when appropriate, followed by publish.py.

`build.py` and migration inventories are historical migration tools, not required for deployment.
`DESIGN_SYSTEM.md`, `AGENTS.md` and `design-system/` document the visual system and component contracts.

## Known launch items
Existing preview noindex/nofollow metadata is intentionally preserved until production indexing is approved. Existing contact form is not connected to a submission backend. Six linked article destinations were absent from the original export and are not fabricated. Review these and the medical content before public indexing. The French locale translates the surrounding UI; article bodies remain in English.

## Public visual design system
The visual guide is at `dist/design-system/index.html` → https://longevityregenmd.fr/design-system/. It includes downloadable brand Markdown and JSON tokens for design tools. The guide is deliberately excluded from search indexing; it remains directly accessible. Update the visual guide and its token copy when the visual identity changes.
