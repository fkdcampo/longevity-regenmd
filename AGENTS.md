# Longevity RegenMD — working instructions

- Read DESIGN_SYSTEM.md and design-system/tokens.json before changing UI.
- Preserve the approved visual identity, physician portraits, Instagram links, articles and FAQ order.
- Preserve the physician-provided Hassan Bennani English FAQ answers exactly.
- French / and English /en/ are the public routes on longevityregenmd.fr. Keep internal links, language switch and metadata consistent.
- The HTML in source-pages/ preserves the Sites export. For content edits, modify English source pages, update localization catalogues, regenerate French templates with localize.py as appropriate, then run publish.py. Existing FR source pages may also be edited directly when needed.
- Assets and actual production CSS/JS live under dist/. Do not regenerate the old build.py migration without reviewing dependencies and input files.
- Run publish.py and verify both locales, navigation, resources, mobile layouts and all three author FAQ sections. Keep medical assertions evidence-based and request clinical review where needed.
- Deploy dist/ as static files. Do not change DNS, e-mail, hosting account settings or indexing policy without authorization.
