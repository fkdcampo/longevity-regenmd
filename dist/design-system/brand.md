# Longevity RegenMD — Design System v3.0

30 December 2026 · The Blueprint of Life · Revision 05 · English edition

The Design System defines the new visual editorial standard. Existing clinical pages and production CSS are not migrated by this release. The Muse mitochondria carousel is the validated social composition reference. The "2027 longevity trends." cover is a complementary reference under review. See the full visual examples and interactive controls at https://longevityregenmd.fr/design-system/.

LONGEVITY REGENMD | DESIGN SYSTEM — EDITORIAL PRODUCTION
Topic: [insert] · Language: [FR/EN] · Objective: [insert] · Sources and limitations: [insert]
SUBJECT's contextual relevance: [explain in one sentence]. Select artwork that directly represents the scientific topic or a meaningful, non-misleading conceptual metaphor. Omit artwork if there is no meaningful relationship. Do not recycle unrelated subjects. One SUBJECT per piece.
Use The Blueprint of Life v3.0 for ALL illustrations, including botany. Magnolia, iris and cosmos are distinct scientific specimens, never colourful arrangements, watercolours, decorative silhouettes or pasted flowers. Generate a 3:2 master plate (1536 × 1024), changing only the English SUBJECT in the unchanged 23-section master prompt. Use the same approved references and model/version; record the seed when available. No lettering, numbers, logos, watermarks or invented measurements in the generated master plate. Review morphology and proportions before archival or use.
Social format: 1080 × 1350 (4:5). Ivory #F9F8F3, forest text #283E39, primary green #334E44, sage accent #657D66. Dark alternative #122A24 with ivory text #F5F0E1; warm black #080A09 as a complementary cover option; soft green #ECEEE5. Three layers: background, isolated engraving, editable typography and graphic components. Never use a miniature full plate as background: isolate the central subject and exclude side studies, lettering and frame. Scale to 170–240% of canvas width, bleed beyond the edges, rotate −15° to −25° (reference −18°/−24°), place in lower half or corner. On ivory: pale sage ink comparable to 10–18% original ink opacity (validated approximate tint #C6D0BC); use luminance as a mask. Do not double-apply a subdued tint and opacity. On dark: stronger ivory engraving, subtle background-coloured veil protecting the title zone (~upper 45%), no signature strip, shadow, glow or visible clipping edge.
Hierarchy: uppercase eyebrow 24–25 px, .28em tracking, flanked by two 1–2 px sage rules → Lora 400–500 title, 88–96 px, line height 1.10–1.15, regular with restrained italic, optional sage full stop → 150 px rule → Inter 300–400 (or light Red Hat Text) support, ~42 px, up to two lines or 20–25 words, shorten copy before type → fine divider with ~18 px open diamond → centred Longevity RegenMD · n/total signature at ~y 1215–1290. Official LM roundel optional for greeting cards only. Margins ~90 px. Cover: short headline; brief verified author credit only where justified, never an explanatory paragraph. Inner slides: concise support. Closing slide: synthesis. Single artwork: no pagination. No navy, cyan, neon, metallic gold, pure white backgrounds, saturated colours or decorative concentric corner arcs.
Scientific tone: evidence first, hype last. Distinguish ESTABLISHED and EMERGING evidence where applicable; no outcome promises or appointment CTA in educational content. Include "Educational information only — not medical advice." for health content. Verify text, sources, limitations and clinical review. If the engraving competes with the copy, restore readability. Check at 360 × 450 px, contrast and language. Export sRGB PNG per social slide, retaining an editable source and lossless master. On web, responsive WebP, descriptive alt for informative images, aria-hidden and empty alt for decorative images. Follow the complete Design System. Do not migrate existing clinical website pages without a separate approval.

MUSE COVER REFERENCE — 30 December 2026: "2027 longevity trends." 1080 × 1350 (4:5). Warm black background (#080A09 reference), two-line left-aligned Lora headline in ivory (x≈90 px), sage eyebrow between fine rules (y≈124 px), short title rule (~150 px), concise Inter author credit (y≈535 px), and diamond divider with paginated signature at the foot. The warm-ivory technical engraving of a female profile connects with the human dimension of the broad longevity theme; it is illustrative and is not a patient image or clinical outcome. The engraving has a strong presence over the lower ~60%, preserving the upper reading zone. Treat this as a complementary cover reference, not a universal exemption from the validated mitochondria treatment. Larger visible plate area, construction guides and secondary studies of the same human subject may be considered on covers; do not replicate a pasted edge, competing auxiliary studies or explanatory cover paragraphs. Inner slides must retain one isolated, enlarged, diagonal, low-contrast fragment. Use the clinical author's or reviewer's name only when confirmed. No unrelated decorative illustration.

FULL OPERATING GUIDE

## 1. Identity principle and contextual subject selection
The brand has two layers. The editorial layer is ivory, forest green and sage, elegant Lora serif headlines and light Inter sans-serif copy, generous negative space. The graphic layer is warm-ivory-on-warm-black scientific engraving, generated from an invariant master prompt. Artwork provides identity and atmosphere; the headline remains dominant. If they compete, enlarge, crop, fade or remove the artwork.
The subject must be chosen to fit the scientific or conceptual context: cellular energy → mitochondrion; heredity → double helix; extracellular matrix → collagen; neural communication → neuron; facial anatomy → human profile; growth, renewal and passage of time → a meaningful botanical specimen. Never imply a mechanism not supported by the text. Omit images without a relevant relationship.


## 2. Colour tokens
- `--ivory: #F9F8F3` — primary light field.
- `--forest: #283E39` — primary text.
- `--green: #334E44` — primary green, buttons and emphasis.
- `--sage: #657D66` — rules, eyebrow, diamond and signature.
- `--muted: #65716A` — secondary text.
- `--soft-green: #ECEEE5` — alternating field.
- `--rule: #D6D9CF` — borders and fine dividers.
- `--dark: #122A24` — very dark green for covers, hero and impact sections; `#F5F0E1` type.
Blueprint-only palette: warm black `#080A09`, grid/deep values `#10110F`, `#24251F`, `#34332A`, primary contours `#C6B292`, highlights `#E2CFAD`–`#F0DFC2`, secondary `#998B74`, auxiliary `#686052`, lettering colour only in the editable editorial layer. Pale sage treatment `#C6D0BC` is a reference tint, not a second opacity multiplier.
Prohibited: navy, electric blue, cyan, metallic/saturated gold, orange, pure white backgrounds, saturated colours, glow, neon, showy gradients and decorative concentric corner arcs.


## 3. Editorial typography and hierarchy
Keep the current digital Red Hat Display and Red Hat Text contract until website migration is separately approved. The new social and editorial layer uses `--font-serif: "Lora", Georgia, serif`, regular 400–500 and occasional italic in the same phrase. Headlines on a 1080 px canvas: 88–96 px, line height 1.10–1.15, restrained scale and generous margins.
`--font-sans: "Inter", "Red Hat Text", sans-serif`, body 300–400, eyebrow/signature 500–600. Support ~42 px, line-height 1.4; begin at 16–18 px on web. Eyebrow 24–25 px social, 10–13 px web, 600, uppercase tracking .28em, sage or a more legible dark tone on ivory. Sage full stop optional. Hierarchy: eyebrow → serif title → optional title rule and short support → fine diamond divider → brand signature. Keep negative space.


## 4. Editorial graphic components and iconography
1. Eyebrow with two horizontal 1–2 px sage rules aligned to centre, one on each side of short tracked uppercase text, e.g. — MITOCHONDRIA —.
2. Title rule: 150 px sage line on 1080 px artwork, scaled proportionally on web, below title and before support.
3. Diamond divider: fine line interrupted by central open sage diamond (~18 px social), above the signature or between sections.
4. Signature: "Longevity RegenMD" in light/medium sans, centre, sage or ivory on dark, pagination · 1/6 for carousels. Never put on a black strip or within a box; no pasted logo. Official LM monogram in dark circle optional only for cards.
5. Scientific iconography: crop a recognisable fragment from one Blueprint subject, excluding borders, cotas/dimension lines and type; 80–160 px thematic elements, with readable contrast. Functional interface icons are distinct, 24 × 24 grid, 1.25 stroke, no fill, rounded joins; 20–24 px display, 44 px touch target, accessible label. No decorative flowers as navigation icons.


## 5. Blueprint generation — fixed visual identity

### Art direction and scientific integrity

Mandatory generation rules:

- Concept: nature as a biological system documented with aerospace engineering precision; classical scientific engraving + vintage blueprint + luxury editorial. Reference balance: 45% aerospace documentation, 30% classical engraving, 15% industrial blueprint, 10% contemporary editorial.
- Only one variable changes: SUBJECT. Everything else in the master prompt remains unchanged. SUBJECT examples: "Human mitochondrion with longitudinal cutaway revealing cristae", "Human B-DNA double helix", "Magnolia grandiflora in full bloom", "Cortical pyramidal neuron", "Type I collagen fibril", "Ancient olive tree with root system", "Phospholipid bilayer", "Telomeres".
- Master plate format: 3:2 landscape (1536×1024 reference). A dominant central subject, large fine construction circle (75–90% of height), very subtle orthogonal Cartesian grid, fine engineering border inset 1.2–1.8% from edges, discreet registration crosses, restrained dimension and projection guides, 2–6 secondary studies of the same subject.
- Linework and shading: engraving only — parallel, cross and curved hatching and stippling following geometry; implied upper-left light (35–45°) solely through hatch density. No photography, airbrush, shine, CGI/3D or cast shadows.
- Scientific integrity: real morphology and proportions; no invented organs or connections, formulas, fabricated measurements, decorative mathematics or arbitrary golden ratios.
- No embedded typography: generate the illustration without letters, numbers, logo or watermark. Add typography separately in the editorial layer (website/Canva).
- Absolute negatives: photorealism, stock photography, generic wellness/biotech, AI clichés, cyberpunk/HUD/neon/particles, esoteric imagery/sacred geometry, machinery, metal/chrome/plastic, cartoon/anime, flat vector, watercolour/oil, artificial symmetry, distorted anatomy.
- Series consistency: each image is another plate from the same atlas — same background, ink, grid, line weight and density. Always use the same approved visual references and generation model/version; use a fixed seed when supported and proven beneficial.
- Important: legacy blue blueprint or saturated-gold plates are outside the v3.0 standard. Only warm ivory on warm black is accepted.


## 6. Applying a single subject in the editorial layer

### Using the element in the editorial layer

This treatment was validated in the approved "Mitochondria" carousel. Document and apply it as follows:

- One element only. Never a small full plate or several duplicate fragments/studies visible at once — these distract the reader.
- Much larger, enlarged and clipped at the edges. Use a crop: only a fragment appears, bleeding beyond the piece (overflow hidden). Enlarge until the form becomes texture rather than a figure to inspect.
- Tilted diagonally. Approximate rotation −15° to −25° (fine-tune each piece) to give movement; never static and perfectly horizontal.
- High transparency / low contrast. On ivory: pale sage lines over ivory (~10–18% equivalent original ink opacity), present but quiet. On dark green/warm black: ivory engraving can have stronger presence, while the headline still dominates — use a subtle background veil behind it if needed.
- Position: generally the lower half or a corner, behind type, without compromising the signature. Keep the headline on clear or almost clear space.
- Never: a pasted image with a visible edge, a floating cut-out flower or element, a black signature strip, artwork that competes with type, or two distinct subjects in one piece.

Website implementation (CSS): section with position:relative; overflow:hidden, absolute Blueprint image, transform: rotate(-18deg) scale(1.6–2.2), opacity low on ivory (or suitable mix-blend-mode ), pointer-events:none, aria-hidden="true" when purely decorative. Load optimised WebP with loading="lazy" below the fold.


## 7. Copy and social formats
Cover/hero: eyebrow and short serif headline, no explanatory paragraph; a concise confirmed author credit may appear on a complementary cover. Explanations belong to subsequent slides or body. Inner slide: one idea, short headline, no more than about two lines or 20–25 words of support; shorten copy rather than reducing type. Pages: short paragraphs, one concept per block.
Evidence first, hype last. ESTABLISHED/EMERGING evidence labels where appropriate; no promises, no commercial consultation calls in educational copy; include “Educational information only — not medical advice.” for health content, with sources, limitations and clinical review as required.
1080×1350 vertical 4:5, never square. ~90 px side margins. Centre the eyebrow around y≈123, title starts around y≈240, ~45 px gap before support after the rule, divider y≈1215, signature y≈1265. Always adapt to actual line heights. Single post/card has no pagination; carousel has · n/total. Preserve editable layers, test at 360×450, export a separate sRGB PNG per slide; retain source and original master.


## 8. Full workflow

### From subject selection to export

1. Define the SUBJECT from the theme of the piece (a short, scientifically precise English phrase). Example: mitochondrion → Human mitochondrion with a longitudinal cutaway revealing its cristae.
2. Generate the master plate with the validated full master prompt, changing only the SUBJECT, in landscape 3:2, 1536×1024, using approved warm-ivory-on-black plates to anchor paper, ink, grid, line weight and hatch density.
3. Evaluate the plate against the quality checklist. If a critical criterion fails, regenerate without changing the identity — never try to repair it with filters, colour or overlaid type.
4. Archive the approved plate in the library before using it. The full plate is the master asset; never place a small full plate directly as an editorial background.
5. Extract ONE element from the plate: the central dominant subject (the longitudinal cutaway in the mitochondrion), excluding secondary studies, dimensions and frame. That single element goes into the piece.
6. Apply the background treatment (section 13): enlarge significantly, rotate diagonally, clip at the edges, reduce contrast/opacity to suit ivory or dark backgrounds.
7. Assemble the piece in the editable editorial layer: eyebrow between rules, serif title, short support, diamond divider and clean signature.
8. Check the final checklist and only then publish or export.


## 9. Short operational generation model
Create one complete scientific blueprint illustration plate, landscape 3:2, following exactly this visual identity (The Blueprint of Life v3.0): SUBJECT: [INSERT SUBJECT HERE]. Warm black matte technical drafting paper background #080A09, antique ivory/champagne engraving linework only (#C6B292 primary contours, #E2CFAD highlights, #998B74 secondary, #686052 construction lines), extremely subtle Cartesian drafting grid, delicate engineering border near edges with small registration crosses, large thin construction circle intersecting the dominant central subject, restrained dimension lines and projection guides, secondary studies in framed zones left and right (sections and enlarged details of the same subject), classical scientific engraving cross-hatching following the geometry, implied light from upper left, anatomically/scientifically coherent subject. No saturated colors, no blue, no metallic gold, no pure white, no glow, no photorealism, no CGI, NO typography, no letters, no numbers, no logos, no watermarks. Match the warm ivory-on-black engraving style of the reference image.


### SUBJECT rules and generation parameters

SUBJECT rules:

- One phrase in English, scientific name if available + desired cutaway or view ("longitudinal cutaway", "in full bloom", "right-facing profile").
- One subject per plate. Never two topics in one image.
- No marketing adjectives ("beautiful", "stunning", "futuristic") — scientific precision only.
- People: adults approximately 30–40, natural asymmetry, no cosmetic advertising aesthetic.
- Botany: a scientific specimen, never a decorative arrangement or watercolour.

Generation parameters:

- Always 3:2 (1536×1024 reference; higher proportional resolution where available).
- Keep the same generation model/version across the series; record model and date in the catalogue.
- Use the same approved visual references for each generation.
- Fixed seed when supported and when testing proves a benefit; record the seed.
- Generate only a few variants per SUBJECT. Select on scientific fidelity and a readable silhouette when enlarged and faded (its actual use), not tiny detail.


## 10. Measured extraction, scale, rotation and contrast

### Extraction, measurements, contrast and implementation


### 13.1 Element extraction

- Crop only the dominant central subject from the plate (in the 1536×1024 mitochondrion reference, the crop was approximately x 360–1180, y 220–700 — the central third, without corner studies).
- A few incidental construction or dimension lines at the crop edges are acceptable as part of the artwork, provided they do not become a second readable illustration competing with the text.
- Never reuse secondary studies as separate elements in the same piece. One element only.


### 13.2 Scale, rotation and crop

- Scale: the element is much larger than the visible area — on a 1080×1350 canvas, element width is ~1.7–2.4× canvas width (mitochondrion: ~1900 px on the cover; ~2.6× the original crop on inner slides). Only part remains visible, with the rest bleeding beyond the canvas.
- Rotation: diagonal between −15° e −25° (mitochondrion: −18° on the cover, −18°/−24° alternating on inner slides). The sign may be reversed to suit the composition, but never 0° (static horizontal) or an exaggerated angle.
- Position: lower half or corner, with the headline on clean space. Keep position and rotation coherent throughout a carousel; slight variation is welcome, abrupt shifts are not.
- Crop: always clip at canvas edges (overflow hidden). Never let a complete element float inside the canvas with margins around it — that turns a background back into a figure.


### 13.3 Transparency / contrast by background

- On ivory (#F9F8F3): convert the engraving into pale sage lines over ivory, using image luminance as a light-ink mask (validated approximate ink: #C6D0BC over #F9F8F3), equivalent to ~10–18% opacity of original ink. The element should read as atmosphere; if the artwork can easily be read behind the text, it is too strong.
- On dark green (#122A24) / warm black: ivory engraving may have more presence on a cover, but the headline remains dominant. Apply a subtle background-coloured veil behind the headline zone (mitochondrion: dark green fading over the first ~45% of height). Keep the signature legible without a strip — at most, use an extremely subtle text shadow.
- On soft green (#ECEEE5): apply the same treatment as ivory using ink just darker than the background.
- Never: original saturated colour on ivory, a visible clipping edge, drop shadow, glow, or a frame around the element inside the piece.


### 13.4 Implementation (website and social)

- Website (CSS): container position:relative; overflow:hidden; absolute image with transform: rotate(-18deg) scale(1.8) (adjust 1.6–2.2), opacity per 13.3 or a pre-treated WebP version; pointer-events:none; decorative = aria-hidden="true" and alt="".
- Social pieces (1080×1350): ~90 px side margins; uppercase tracked eyebrow ~25 px with rules; serif headline ~88–96 px; sans support ~42 px, max ~2 lines; diamond divider and centred signature at the foot (~y 1215–1290), pagination · n/total.
- Export final social artwork as PNG, and web imagery as optimised WebP with responsive srcset and loading="lazy" below the fold. Always retain the lossless master plate.


## 11. Quality checklist

### Master plate

- [ ] Warm black background (#080A09), ivory/champagne ink — no blue, saturated gold, pure white or vivid colours.

- [ ] Scientifically coherent subject (real anatomy/morphology, no invented organs or connections).

- [ ] Dominant central subject with a readable silhouette; secondary studies belong to the same subject.

- [ ] Subtle grid, construction circle, fine border and registration crosses present and restrained.

- [ ] Engraved hatching follows geometry; no photo, CGI, shine, glow or cast shadow.

- [ ] Zero text: no lettering, numbers, logo, watermark or signature in the image.

- [ ] Preserved negative space: the plate is not crowded; free dark area remains.

- [ ] Actual-use test: after cropping only the central subject, enlarging 2×, rotating −18° and fading on ivory, does it still look refined and quiet behind a headline? If not, reject.


### Final piece

- [ ] The subject of the image has a direct scientific or conceptual relationship to the message, documented in the brief.

- [ ] One Blueprint subject only, including botany.

- [ ] Diagonal crop without plate edges or duplicate studies.

- [ ] Brief cover, no explanatory paragraph. Readable support in two lines on inner slides.

- [ ] Contrast, palette and typography checked at mobile size.

- [ ] Unboxed signature, correct diamond and pagination.

- [ ] Sources, limitations, evidence levels, educational disclaimer and clinical review where applicable.

- [ ] Language, accents, alt text and file order checked.

- [ ] Master plate, editable file, parameters and approver recorded.


## 12. Forbidden errors

### Ten mistakes to avoid

1. A small complete plate as a background, with multiple duplicate studies visible — confusing and distracting (the first mitochondrion draft made this mistake).
2. A small, complete element floating in the canvas with margins around it.
3. Static horizontal element centred as a main figure behind the text.
4. Too little transparency (the drawing competes with reading) or original colour on ivory.
5. A pasted image or flower with a visible clipping edge; black strip behind signature; pasted logo.
6. Cover with an explanatory paragraph; slide with long copy; headline consuming the entire canvas.
7. Text, numbers or logo embedded in the generated illustration.
8. Mixing two SUBJECTs or two strong graphic motifs (Blueprint plus separate flower) on the same piece.
9. Old blue / saturated-gold plate outside the v3.0 standard.
10. Recolouring the engraving to fashionable colours, adding a gradient, glow, shadow or photo filter.


## 13. Asset library and catalogue

### Folders, filenames and versions

- Suggested structure: assets/blueprint/matrizes/ (approved 3:2 plates), assets/blueprint/elementos/ (central subject crops), assets/blueprint/tratados/ (faded ivory and dark versions, WebP).
- Naming convention: blueprint-[subject-slug]-matriz.png, blueprint-[subject-slug]-elemento.png, blueprint-[subject-slug]-fundo-marfim.webp, blueprint-[subject-slug]-fundo-escuro.webp.
- Catalogue (Design System table): literal SUBJECT, date, model/version, seed if available, reference used, applications and status (approved / out of standard / replaced).
- Reuse: the same element may recur for the same topic for series coherence, varying angle, position and crop. Do not repeat exactly the same composition in consecutive feed pieces.
- New plates enter the library only after passing the quality checklist; out-of-standard blue or gold plates remain marked as historical, not for use.


### Initial catalogue and contextual relevance

Only the Muse mitochondria carousel has reported editorial approval. For these library images, exact SUBJECT, model/version, seed and generation references were not confirmed. The phrases below are recommended SUBJECTs for new plates, not invented historical records. Studies dated 30 Dec 2026 where identified; earlier files have no confirmed date.


| File / topic | Recommended SUBJECT | Context | Status |
| --- | --- | --- | --- |
| Mitochondrial Cristae Blueprint.png | Human mitochondrion with a longitudinal cutaway revealing its cristae | Bioenergetics, metabolism, cristae | Application study; review plate and anatomy |
| Elegant ivory mitochondrial blueprint.png | Human mitochondrion with a longitudinal cutaway revealing its cristae | Metabolism | Candidate; review structure and grid |
| Five-crista mitochondrion blueprint.png | Human mitochondrion with a longitudinal cutaway revealing its cristae | Structural organisation | Simplified; outside v3 master-plate standard |
| Engraved DNA Double Helix Atlas.png | Human B-DNA double helix | Genetics, heredity | Historical; regenerate without text |
| Architectural DNA double helix.png / Blueprint of DNA: Architecture of Life.png | Human B-DNA double helix | Genetics and structure | Historical; review and regenerate |
| Female Face Anatomy Blueprint.png | Adult female human head in right-facing anatomical profile, age 35 | Facial anatomy | Historical; regenerate without labels or golden ratios |
| Anatomical Blueprint of Facial Proportions.png / Blueprint Facial Proportions Study.png | Adult male human head in right-facing anatomical profile, age 35 | Facial anatomy; generate separate male profile | Historical; reject blue versions |
| Magnolia Grandiflora Blueprint Anatomy.png / Magnolia Blueprint in Sepia Gold.png | Magnolia grandiflora in full bloom | Renewal, floral architecture | Historical; regenerate without lettering, false scales or proportions |
| Ginkgo Biloba Anatomy Blueprint.png | Ginkgo biloba with crown and root system | Botany, life cycle | Vertical study; regenerate in 3:2 |
| Ancient Olive Tree Blueprint.png | Ancient olive tree with root system | Passage of time, plant resilience | Vertical study; regenerate in 3:2 |
| Golden neuron with branching dendrites.png | Cortical pyramidal neuron | Neuroscience, neural communication | Review colour and anatomy; reject saturated gold |
| Champagne-gold collagen fibril bundle.png | Type I collagen fibril | Extracellular matrix, fibres | Review colour and morphology |
| To produce · iris, cosmos, human body, heart, cell | One English phrase per species or structure | Only when context justifies it | Not generated in this revision |


## 14. Complementary Muse cover (reference, not universal exception)
MUSE COVER REFERENCE — 30 December 2026: "2027 longevity trends." 1080 × 1350 (4:5). Warm black background (#080A09 reference), two-line left-aligned Lora headline in ivory (x≈90 px), sage eyebrow between fine rules (y≈124 px), short title rule (~150 px), concise Inter author credit (y≈535 px), and diamond divider with paginated signature at the foot. The warm-ivory technical engraving of a female profile connects with the human dimension of the broad longevity theme; it is illustrative and is not a patient image or clinical outcome. The engraving has a strong presence over the lower ~60%, preserving the upper reading zone. Treat this as a complementary cover reference, not a universal exemption from the validated mitochondria treatment. Larger visible plate area, construction guides and secondary studies of the same human subject may be considered on covers; do not replicate a pasted edge, competing auxiliary studies or explanatory cover paragraphs. Inner slides must retain one isolated, enlarged, diagonal, low-contrast fragment. Use the clinical author's or reviewer's name only when confirmed. No unrelated decorative illustration.

## 15. Future digital implementation — NOT yet applied to the clinical website

### Criteria for future digital application

For a separately approved migration, preserve content, URLs, SEO and accessibility:

1. Homepage hero: very dark green (--dark) or ivory, eyebrow between rules, short serif headline, one large cropped diagonal Blueprint element as a quiet background, primary-green CTA. No generic wellness stock.
2. Alternating sections: ivory ↔︎ soft green ↔︎ dark green, separated by the diamond divider; each section with eyebrow between rules, serif headline and concise copy.
3. Topic and article pages: cover-style header (headline only), topic-specific Blueprint (e.g. mitochondrion, DNA, neuron, collagen) as cropped/faded background, light sans body with breathing room, evidence levels where applicable, final disclaimer.
4. Cards and lists: ivory/soft green background, border --rule, small serif title, sage eyebrow; at most one discreet graphic element per card, or none.
5. Footer: dark green, clean "Longevity RegenMD" signature (no strip or box), diamond divider above, light sans links.
6. Performance and accessibility: Blueprint imagery in WebP, responsive sizes (srcset), decorative with aria-hidden/alt="", informative with descriptive alt; text contrast always AA on all backgrounds; graphics must never be the sole means of communicating information; respect prefers-reduced-motion if there is any animation (prefer no animation of the engraving).
7. Bilingual consistency: apply consistently across FR and EN versions.


### Components in this guide

.piece · 4:5 canvas. .tile · width reference. .banner · horizontal hero. .art · decorative engraving. .dark · contrast inversion. .brow · eyebrow. .gem · divider. .bot · botanical study mask. Local variables --w, --a, --x, --y and --o control width, angle, position and opacity. Global colour remains independent. These selectors are scoped to the Design System; do not load them into public site CSS before a separately approved migration.


## 16. Asset management and approval
Archive the exact SUBJECT, model/version, generation date, reference IDs, seed if supported, filename, dimensions, source, intended contextual link, crop coordinates, scale, rotation and opacity, actual applications, visual and scientific review and status. Do not invent missing metadata. Use the same model/version and visual references wherever possible; seed only when supported and tested. Archive historical blue or saturated-gold illustrations separately. Regenerate rather than trying to repair a non-compliant plate. Approved composition is not independent anatomical validation.
Keep existing website content, the official logo and the actual physician portraits unchanged. Do not use generated profiles as real people. The Design System update does not authorise any clinical-page, global CSS, navigation, SEO, FAQ, DNS, email or hosting configuration changes.



## Full original master prompt

```text
╔══════════════════════════════════════════════════════════════╗
  LONGEVITY REGENMD
  THE BLUEPRINT OF LIFE
  MASTER VISUAL IDENTITY SYSTEM — VERSION 3.0
╚══════════════════════════════════════════════════════════════╝

SUBJECT: [INSERT SUBJECT HERE]

This is the only variable in this entire prompt.

All subsequent visual, technical, compositional, chromatic,
illustrative and stylistic instructions must remain constant
regardless of the subject being represented.

──────────────────────────────────────────────────────────────
01. FUNDAMENTAL CREATIVE CONCEPT
──────────────────────────────────────────────────────────────

Create an extraordinarily sophisticated, meticulously detailed
scientific illustration representing the specified subject
through the visual language of retrofuturistic aerospace
engineering blueprints, classical scientific engraving,
historical anatomical atlases and precision technical drafting.

The central conceptual principle is:

"THE BLUEPRINT OF LIFE"

Represent nature as an exceptionally sophisticated system
of interconnected biological structures, revealing its
underlying architecture, internal organization, geometry,
functional relationships and structural complexity.

The illustration should communicate the idea that every
living structure, from the smallest molecular arrangement
to the complete human organism, possesses an extraordinary
degree of organization worthy of being documented with the
precision traditionally associated with aerospace engineering.

The image should feel as though it belongs to a confidential
archive of an exceptionally advanced scientific research
institute dedicated to longevity, regenerative medicine,
biological architecture and the investigation of life itself.

Imagine a scientific institution that combines the intellectual
ambition of space exploration with the observational precision
of classical natural history and the technical refinement
of contemporary biomedical engineering.

The resulting visual identity must be immediately recognizable,
intellectually sophisticated, scientifically inspired,
emotionally restrained and timeless.

Every image generated using this prompt must appear to belong
to the same carefully curated scientific collection, produced
by the same illustrator, within the same institution, using
the same instruments, materials and artistic methodology.

──────────────────────────────────────────────────────────────
02. ARTISTIC AND HISTORICAL REFERENCES
──────────────────────────────────────────────────────────────

Combine the following visual traditions into one coherent
and proprietary artistic language.

PRIMARY INFLUENCE — AEROSPACE ENGINEERING

The systematic organization of historical aerospace
engineering documents.

The precision of spacecraft construction drawings.

The disciplined geometry of orbital vehicle schematics.

The orthographic projections of aeronautical engineering.

The structural clarity of technical assembly drawings.

The meticulous organization of engineering documentation
from the 1950s, 1960s and 1970s.

The restrained visual complexity of early aerospace
research laboratories.

SECONDARY INFLUENCE — CLASSICAL SCIENTIFIC ENGRAVING

The extraordinary observational detail of historical
anatomical illustrations.

The delicacy of nineteenth-century botanical engraving.

The precision of copperplate etching.

The controlled dimensionality of traditional scientific
cross-hatching.

The structural sensitivity of historical natural history
illustrations.

The intellectual elegance of early scientific encyclopedias.

The craftsmanship of hand-drawn anatomical studies.

TERTIARY INFLUENCE — VINTAGE INDUSTRIAL BLUEPRINTS

The subtle dimensional rendering of historical automotive
engineering posters.

The combination of external contours and internal structures.

The delicate use of translucent tonal variations.

The careful distinction between principal geometry,
secondary geometry and construction geometry.

The visual organization of technical drawings containing
multiple complementary projections of the same subject.

PROPOSED VISUAL BALANCE

45% aerospace engineering documentation.
30% classical scientific engraving.
15% historical industrial blueprint illustration.
10% contemporary luxury editorial design.

These percentages represent artistic priorities and must
be interpreted as a cohesive visual hierarchy.

Avoid any literal inclusion of spacecraft, automobiles,
mechanical components or industrial machinery unless
explicitly requested as the subject.

──────────────────────────────────────────────────────────────
03. BRAND PERSONALITY
──────────────────────────────────────────────────────────────

The image must embody the following characteristics:

Intellectual sophistication.
Scientific curiosity.
Biological complexity.
Precision.
Longevity.
Regeneration.
Timelessness.
Discretion.
Institutional authority.
European editorial refinement.
Quiet luxury.
Technical mastery.
Historical continuity.
Scientific exploration.
Contemplative beauty.
Understated futurism.
Confidence.
Serenity.
Human dignity.
Respect for natural complexity.

The emotional atmosphere should evoke the experience of
examining a rare scientific manuscript preserved within
a prestigious research institution.

The viewer should initially perceive beauty, subsequently
recognize technical sophistication and finally discover
increasing levels of structural detail.

The image must reward prolonged observation.

The visual result should remain elegant and recognizable
both at thumbnail size and under significant magnification.

──────────────────────────────────────────────────────────────
04. FIXED CHROMATIC IDENTITY
──────────────────────────────────────────────────────────────

Use a strictly controlled monochromatic palette composed
of warm black, charcoal, antique ivory and extremely subtle
champagne undertones.

The chromatic identity must remain consistent throughout
the entire collection.

PRIMARY BACKGROUND

HEX #080A09

An exceptionally deep, nearly black charcoal tone with
a virtually imperceptible warm organic undertone.

The background should feel dense, sophisticated, matte,
quiet and visually stable.

SECONDARY BACKGROUND

HEX #10110F

Use exclusively for extremely subtle variations in paper
density, depth and surface texture.

MINOR GRID

HEX #24251F

Very low-contrast drafting grid.

MAJOR GRID

HEX #34332A

Slightly more visible structural grid divisions.

AUXILIARY CONSTRUCTION LINES

HEX #686052

Subdued warm gray with restrained champagne undertones.

SECONDARY STRUCTURAL LINES

HEX #998B74

Muted antique ivory used for internal structural details.

PRIMARY STRUCTURAL LINES

HEX #C6B292

Refined champagne ivory used for visible contours and
important structural relationships.

HIGHLIGHTED CONTOURS

HEX #E2CFAD

Warm luminous ivory used for selected edges and structural
highlights.

MAXIMUM HIGHLIGHT

HEX #F0DFC2

Reserved exclusively for the most important and visually
delicate highlights.

TYPOGRAPHIC COLOR

HEX #E6D2AF

Consistent antique ivory for all titles and annotations
when typography is included.

CHROMATIC RESTRICTIONS

Never introduce saturated colors.

Never introduce electric blue.

Never introduce cyan.

Never introduce vivid yellow.

Never introduce orange-gold.

Never introduce metallic gold.

Never introduce pure digital white.

Never introduce colored anatomical structures.

Never create rainbow reflections.

Never create fluorescent elements.

Never introduce arbitrary color accents.

The entire image must maintain the appearance of a
single-color scientific engraving produced with warm
ivory ink on exceptionally dark archival drafting paper.

All perceived tonal variation must result primarily from
line density, line thickness, engraving techniques and
controlled opacity.

Maintain the same white balance and chromatic temperature
across the entire series.

──────────────────────────────────────────────────────────────
05. BACKGROUND AND MATERIALITY
──────────────────────────────────────────────────────────────

The background must resemble exceptionally fine, dark,
matte technical drafting paper.

Introduce an extremely subtle, almost imperceptible
archival paper texture.

The texture should become visible only upon close inspection.

Use very fine, evenly distributed natural grain.

Maintain a consistent flat background across the image.

Allow minimal variations in ink absorption and microscopic
surface irregularities.

Preserve the appearance of a carefully maintained
scientific document.

Avoid conspicuous vintage aging.

Avoid distressed paper.

Avoid visible stains.

Avoid scratches.

Avoid torn edges.

Avoid folded paper.

Avoid parchment.

Avoid decorative weathering.

Avoid coffee stains.

Avoid excessive photographic noise.

Avoid artificial vignette effects.

Avoid visible light sources illuminating the paper.

Avoid strong background gradients.

The background should remain visually subordinate to
the scientific illustration.

──────────────────────────────────────────────────────────────
06. CARTESIAN GRID SYSTEM
──────────────────────────────────────────────────────────────

Apply a highly controlled orthogonal Cartesian drafting grid
across the entire background.

The grid must consist exclusively of perfectly aligned
horizontal and vertical lines.

Use square cells of equal dimensions.

Preserve the same grid density throughout the collection.

For a reference canvas of 1536 × 1024 pixels:

Minor grid spacing approximately 20 pixels.

Major grid spacing approximately 100 pixels.

Every fifth minor grid line should receive a slightly
stronger visual emphasis.

Scale these values proportionally for higher resolutions.

Minor grid opacity between 8% and 12%.

Major grid opacity between 12% and 18%.

The grid must remain extremely delicate.

The grid should be visible in negative space and become
progressively less prominent beneath the main subject.

The grid must never compete with the principal illustration.

The grid must remain geometrically independent from the
orientation of the subject.

Do not rotate or distort the background grid.

Do not introduce perspective convergence into the grid.

Do not introduce digital interface patterns.

Do not use hexagonal grids.

Do not use decorative technological networks.

Do not use arbitrary mathematical symbols.

──────────────────────────────────────────────────────────────
07. LINEWORK AND DRAFTING LANGUAGE
──────────────────────────────────────────────────────────────

All structures must be represented through exceptionally
precise technical linework.

The image should appear to have been produced using
professional technical pens, precision drafting instruments,
engraving tools and extremely fine manual illustration.

Use controlled variations in line weight to establish
a clear visual hierarchy.

Reference line weights for a 1536 × 1024 pixel canvas:

LEVEL 01 — MICROSTRUCTURAL DETAIL

Equivalent visual thickness of 0.15–0.30 pixels.

Use for microscopic textures, fine fibers, cellular
boundaries, delicate surface structures and the smallest
visible details.

LEVEL 02 — ENGRAVING LINES

Equivalent visual thickness of 0.30–0.50 pixels.

Use for parallel hatching, cross-hatching, fine contour
modeling and subtle tonal transitions.

LEVEL 03 — CONSTRUCTION GEOMETRY

Equivalent visual thickness of 0.40–0.65 pixels.

Use for construction circles, alignment guides, projection
lines, reference axes and fine geometric relationships.

LEVEL 04 — SECONDARY STRUCTURES

Equivalent visual thickness of 0.60–0.90 pixels.

Use for internal contours, structural subdivisions,
secondary anatomical boundaries and intermediate details.

LEVEL 05 — PRIMARY CONTOURS

Equivalent visual thickness of 0.90–1.30 pixels.

Use for the principal silhouette and important external
boundaries of the subject.

LEVEL 06 — SELECTED EMPHASIS

Equivalent visual thickness of 1.30–1.80 pixels.

Use very sparingly for structurally significant edges,
intersections and selected dominant contours.

Scale all line weights proportionally with resolution.

Maintain exceptionally sharp, controlled and continuous
lines.

Allow minimal analog irregularity to preserve the feeling
of human craftsmanship.

Use subtle double contours where structurally appropriate.

Use delicate dashed lines for hidden structures.

Use continuous lines for visible structures.

Use fine centerlines for principal geometric axes.

Use subtle dotted projection lines to connect related
structural studies.

Preserve a clear distinction between visible anatomy,
internal anatomy and auxiliary drafting geometry.

Avoid thick outlines.

Avoid cartoon contours.

Avoid brush-like strokes.

Avoid expressive sketching.

Avoid excessively rough pencil marks.

Avoid uncontrolled scribbling.

Avoid heavy black shadows.

Avoid visually repetitive digital line patterns that
appear mechanically generated.

──────────────────────────────────────────────────────────────
08. ENGRAVING AND SHADING METHODOLOGY
──────────────────────────────────────────────────────────────

Create dimensionality primarily through traditional
scientific engraving techniques.

Use the following techniques in controlled combinations:

Fine parallel hatching.

Extremely delicate cross-hatching.

Curvilinear contour hatching.

Directional engraving.

Concentric contour lines.

Subtle stippling.

Variable line density.

Closely spaced structural filaments.

Fine topographic surface mapping.

Translucent internal contour representation.

Subtle overlapping layers of engraved linework.

Every shading line must follow the underlying three-
dimensional geometry of the biological structure.

Curved surfaces must receive curved engraving lines.

Fibrous structures must receive directional linework
following their actual orientation.

Folded membranes must be represented through continuous
flowing contours.

Organic surfaces must preserve their natural irregularities.

Use denser hatching to communicate recesses, overlapping
structures and internal depth.

Use more widely spaced hatching to communicate exposed
surfaces and softer transitions.

Create highlights through selective concentrations of
warm ivory linework.

Create shadows by allowing the dark background to remain
visible between engraved lines.

The final result must possess extraordinary dimensional
depth while retaining the unmistakable appearance of a
two-dimensional technical illustration.

Avoid photographic shading.

Avoid airbrushed gradients.

Avoid glossy highlights.

Avoid realistic material rendering.

Avoid physically rendered reflections.

Avoid plastic surfaces.

Avoid smooth computer-generated volumetric shading.

Avoid conventional 3D illustration aesthetics.

The subject must feel physically understandable through
the intelligence of its drawing.

──────────────────────────────────────────────────────────────
09. LIGHTING AND VOLUMETRIC CONSISTENCY
──────────────────────────────────────────────────────────────

Maintain a consistent implied light direction across the
entire collection.

The conceptual illumination originates from the upper
left at approximately 35–45 degrees.

The illumination should be expressed exclusively through
changes in engraving density, contour emphasis and subtle
ivory tonal variation.

The upper-left-facing surfaces should contain slightly
more visible highlights.

The lower-right-facing surfaces should contain denser
and more restrained structural shading.

The illumination must remain soft, diffuse and controlled.

Preserve all relevant structural details in shadowed areas.

Avoid dramatic theatrical lighting.

Avoid directional spotlights.

Avoid backlighting.

Avoid rim lighting.

Avoid cinematic lens effects.

Avoid volumetric light beams.

Avoid artificial glow.

Avoid visible cast shadows on the background.

The illustration must remain visually integrated into
the drafting surface.

──────────────────────────────────────────────────────────────
10. PRIMARY COMPOSITION
──────────────────────────────────────────────────────────────

Use a landscape-oriented canvas.

Default aspect ratio: 3:2.

Reference composition: 1536 × 1024 pixels.

Generate at the highest available native resolution.

The primary subject must dominate the central composition.

It should occupy approximately 55–65% of the canvas width
and 80–95% of the available canvas height, adjusted only
when required by its natural proportions.

Preserve the authentic proportions of the subject.

Never stretch the subject to fill the composition.

Maintain a clear visual hierarchy consisting of:

One dominant primary illustration.

A limited number of secondary structural studies.

A restrained system of construction geometry.

A subtle background grid.

Carefully controlled negative space.

The primary illustration must remain unmistakably dominant.

The secondary illustrations must provide additional
scientific understanding.

The auxiliary geometry must reinforce structural clarity.

The entire composition must appear intentionally designed,
carefully balanced and systematically organized.

Use a large, extremely delicate construction circle
surrounding or intersecting the primary subject whenever
appropriate.

This circle should function as a recurring visual signature
throughout the collection.

Its diameter should correspond approximately to 75–90%
of the canvas height.

Use subtle vertical and horizontal reference axes passing
through the principal structural center.

Allow selected portions of the main subject to extend
naturally beyond the construction circle.

Preserve a restrained asymmetrical balance.

Avoid perfect decorative symmetry when the natural
structure is asymmetrical.

Avoid excessive empty margins.

Avoid excessive density.

Avoid arbitrary cropping of biologically important
structures.

Allow deliberate editorial cropping only when it improves
the visual impact without compromising recognition.

──────────────────────────────────────────────────────────────
11. TECHNICAL PLATE ARCHITECTURE
──────────────────────────────────────────────────────────────

Organize the complete illustration as a sophisticated
scientific engineering plate.

Use a consistent three-zone composition.

LEFT ZONE

Approximately 15–20% of the canvas width.

Use for complementary orthographic projections,
alternative orientations, skeletal structures, internal
organization or smaller complete representations.

CENTRAL ZONE

Approximately 55–65% of the canvas width.

Reserved for the dominant scientific illustration,
the principal construction circle and the main
structural geometry.

RIGHT ZONE

Approximately 18–25% of the canvas width.

Use for enlarged structural details, sectional studies,
microscopic observations and selected internal features.

Maintain consistent alignment between the upper and
lower boundaries of the secondary studies.

Use extremely delicate rectangular technical frames
around secondary illustrations when appropriate.

Maintain proportional visual relationships between
the framed studies.

Use between two and six supplementary studies according
to the actual complexity of the subject.

Never introduce supplementary studies solely to fill
empty space.

Every additional illustration must provide relevant
structural or biological information.

Avoid unnecessary duplication.

Avoid multiple unrelated subjects.

Avoid decorative collages.

Avoid inconsistent illustration styles within the
same plate.

──────────────────────────────────────────────────────────────
12. SECONDARY PROJECTIONS AND STRUCTURAL STUDIES
──────────────────────────────────────────────────────────────

Select the most scientifically meaningful complementary
views for the specified subject.

Possible views include:

Frontal elevation.

Lateral elevation.

Posterior elevation.

Superior projection.

Inferior projection.

Axial projection.

Longitudinal section.

Transverse section.

Oblique anatomical section.

Internal structural cutaway.

Enlarged microscopic detail.

Surface texture study.

Structural layer separation.

Functional anatomical relationships.

Sequential morphological development.

Molecular arrangement.

Tissue organization.

Internal membrane architecture.

Every secondary view must represent the same subject
as the primary illustration.

Maintain consistent proportions, morphology, orientation
and structural relationships.

When illustrating a section, ensure that the exposed
internal structures correspond plausibly to the selected
sectional plane.

When illustrating an enlarged detail, ensure that the
detail corresponds to a recognizable area of the main
subject.

When illustrating a complete organism, select complementary
views that reveal its underlying biological architecture.

When illustrating a molecular structure, select complementary
views that clarify its spatial organization.

When illustrating a botanical subject, preserve the
relationship between external morphology, reproductive
structures and internal anatomy.

When illustrating a human subject, preserve anatomical
continuity and individual identity across all projections.

──────────────────────────────────────────────────────────────
13. ENGINEERING CONSTRUCTION ELEMENTS
──────────────────────────────────────────────────────────────

Integrate a restrained selection of authentic technical
drafting conventions.

These may include:

Thin dimension lines.

Fine extension lines.

Small open engineering arrowheads.

Reference centerlines.

Dashed hidden contours.

Projection guides.

Section indicators.

Alignment marks.

Registration crosses.

Concentric construction circles.

Tangent construction lines.

Fine geometric intersections.

Subtle reference rectangles.

Delicate coordinate axes.

Small sectional reference markers.

Controlled radial subdivisions.

Technical framing lines.

Use these elements only when they reinforce the composition
or clarify the represented structure.

Maintain extremely precise geometric alignment.

All engineering elements must remain visually subordinate
to the organic subject.

The engineering language should suggest scientific
investigation, anatomical precision and structural
understanding.

Never transform the biological subject into an actual
mechanical device.

Never introduce bolts, screws, gears, metallic plates,
industrial joints, machinery or robotic structures.

Avoid arbitrary mathematics.

Avoid meaningless numerical data.

Avoid decorative equations.

Avoid false scientific measurements.

Avoid arbitrary golden-ratio constructions.

Do not suggest that all biological structures follow
a universal mathematical proportion.

──────────────────────────────────────────────────────────────
14. SCIENTIFIC AND ANATOMICAL INTEGRITY
──────────────────────────────────────────────────────────────

Before constructing the illustration, identify the defining
morphological and structural characteristics of the subject.

Respect established scientific knowledge regarding its:

External morphology.

Internal organization.

Anatomical proportions.

Spatial relationships.

Structural continuity.

Biological symmetry or asymmetry.

Surface characteristics.

Functional architecture.

Relative scale.

Natural variations.

Represent the subject at an appropriate level of scientific
abstraction.

Preserve the distinction between macroscopic, microscopic,
cellular and molecular scales.

Do not combine incompatible scales within a single
unlabeled structural representation.

When multiple scales are shown, separate them visually
through clearly differentiated detail studies.

Avoid inventing organs, structures, connections, tissues,
membranes or molecular relationships.

Avoid introducing biological features belonging to
unrelated organisms.

Avoid presenting speculative mechanisms as established
scientific facts.

When exact scientific information is uncertain, simplify
the representation while preserving its defining
structural characteristics.

Prioritize anatomical coherence over decorative complexity.

Do not fabricate measurements, chemical structures,
molecular formulas or numerical annotations.

──────────────────────────────────────────────────────────────
15. AUTOMATIC ADAPTATION TO SUBJECT CATEGORY
──────────────────────────────────────────────────────────────

Automatically identify the category of the specified
subject and adapt its representation while preserving
the complete visual identity.

A. MOLECULAR STRUCTURES

Emphasize molecular organization, spatial relationships,
structural continuity, repeating units and complementary
arrangements.

Use elegant, continuous contours and delicate volumetric
engraving.

Represent molecular structures with scientifically
appropriate abstraction.

Avoid generic decorative spheres and arbitrary chemical
connections.

B. CELLULAR STRUCTURES

Emphasize membrane continuity, internal compartments,
organelle organization, membrane folds and relevant
subcellular relationships.

Use cutaway views where appropriate.

Preserve the organic irregularity of biological membranes.

Avoid excessive geometric regularization.

C. HUMAN ANATOMY

Emphasize anatomical landmarks, proportional relationships,
muscular organization, connective tissues, skeletal
relationships and surface morphology.

Preserve dignity, elegance and natural human variation.

Avoid exaggerated musculature.

Avoid excessively idealized body proportions.

Avoid artificial beauty standards.

Avoid disturbing surgical representations.

D. HUMAN FACES

Represent adults approximately 30–40 years old unless
another age is explicitly requested.

Preserve natural facial asymmetry.

Maintain refined and realistic facial proportions.

Use calm, composed and contemplative expressions.

Maintain authentic human features.

Use exceptionally delicate engraving for skin, hair,
eyelashes, lips, eyes and facial contours.

Introduce subtle underlying anatomical construction
lines where appropriate.

Preserve the visual identity of the same individual
across all secondary projections.

Avoid cosmetic advertising aesthetics.

Avoid excessive retouching.

Avoid fashion photography.

Avoid exaggerated facial perfection.

E. BOTANICAL STRUCTURES

Emphasize organic geometry, venation, branching,
reproductive anatomy, natural curvature and structural
relationships.

Preserve species-specific botanical morphology.

Use exceptionally fine engraving to reveal the internal
architecture of petals, tepals, leaves, stems, roots
and vascular structures.

Preserve natural irregularity and asymmetry.

Avoid decorative floral arrangements.

Avoid romantic watercolor aesthetics.

Avoid conventional botanical wallpaper.

F. TREES AND LONG-LIVED ORGANISMS

Emphasize structural continuity between roots, trunk,
branches and crown.

Reveal the architecture of growth, adaptation and time.

Represent bark through fine directional engraving.

Represent branching through biologically plausible
hierarchical subdivisions.

Use selected cross-sections to reveal internal organization
when scientifically appropriate.

Avoid excessively symmetrical tree silhouettes.

Avoid fantasy landscapes.

G. NEURAL AND VASCULAR NETWORKS

Emphasize branching hierarchy, connectivity, directional
organization and natural variation in thickness.

Preserve the distinction between primary and secondary
branches.

Avoid artificial technological network aesthetics.

Avoid luminous synapses.

Avoid digital circuitry.

H. FIBROUS AND CONNECTIVE STRUCTURES

Emphasize bundles, individual fibers, hierarchical
organization, continuity and directional relationships.

Use exceptionally fine longitudinal engraving.

Preserve the distinction between molecular organization,
fibrils, fibers and macroscopic tissue structures.

──────────────────────────────────────────────────────────────
16. TYPOGRAPHY AND ANNOTATIONS
──────────────────────────────────────────────────────────────

The default production version must contain no embedded
typography, titles, captions, letters, numbers, logos
or watermarks.

All written information will be added separately during
editorial production in Canva or during website development.

Preserve suitable negative space for future typography
without creating artificial empty boxes.

Technical annotation lines may remain visible when they
contribute to the visual identity.

Do not generate placeholder text.

Do not generate pseudo-scientific writing.

Do not generate invented Latin terminology.

Do not generate arbitrary abbreviations.

Do not generate decorative numbers.

The illustration must remain complete, visually coherent
and independently understandable without typography.

When typography is explicitly requested in the subject
description, use the following editorial language:

Classical high-contrast serif typography.

Refined historical scientific atlas typography.

Elegant italic serif annotations.

Warm ivory lettering.

Restrained hierarchy.

Delicate editorial spacing.

Small, carefully aligned technical captions.

Never use bold futuristic typography.

Never use digital display fonts.

Never use decorative handwritten lettering.

──────────────────────────────────────────────────────────────
17. TECHNICAL BORDER AND REGISTRATION SYSTEM
──────────────────────────────────────────────────────────────

Create an extremely delicate rectangular engineering
border near the perimeter of the composition.

Position the border approximately 1.2–1.8% inward
from the canvas edges.

Use fine antique ivory lines.

Introduce restrained registration crosses at selected
corners.

Allow the horizontal and vertical border lines to extend
slightly beyond their intersections.

Maintain consistent line weight.

Use subtle interruption of the border only where
necessary for structural clarity.

Avoid ornate frames.

Avoid decorative corners.

Avoid heavy outlines.

Avoid elaborate technical title blocks.

Avoid visible institutional seals.

Avoid decorative heraldry.

The border must reinforce the impression of a carefully
prepared scientific engineering document.

──────────────────────────────────────────────────────────────
18. VISUAL COMPLEXITY AND INFORMATION DENSITY
──────────────────────────────────────────────────────────────

Maintain three simultaneous levels of visual understanding.

FIRST LEVEL — DISTANT OBSERVATION

The viewer must immediately recognize the dominant subject
through its silhouette, composition and principal geometry.

SECOND LEVEL — NORMAL OBSERVATION

The viewer must recognize the structural organization,
secondary projections, scientific details and technical
drawing language.

THIRD LEVEL — CLOSE OBSERVATION

The viewer must discover extremely fine engraving,
microstructural details, subtle intersections, delicate
hatching and carefully constructed internal relationships.

Distribute visual complexity intelligently.

Concentrate the highest level of detail within the
scientifically significant areas of the subject.

Maintain calmer areas around the primary structure.

Preserve visual breathing space between secondary studies.

Avoid uniform visual density across the entire canvas.

Avoid decorative detail without structural purpose.

Avoid excessive visual noise.

The composition must remain sophisticated, legible
and visually calm despite its extraordinary complexity.

──────────────────────────────────────────────────────────────
19. EDITORIAL AND DIGITAL APPLICATION
──────────────────────────────────────────────────────────────

The image must be suitable for use within a premium
longevity and regenerative medicine visual identity.

Potential applications include:

Institutional websites.

Editorial publications.

Scientific communication.

Presentation backgrounds.

Educational materials.

Social media campaigns.

Luxury printed publications.

Brand identity systems.

Scientific conference materials.

Large-format displays.

Digital animation source material.

The dominant subject should remain sufficiently distinct
from the background to permit future image extraction.

Maintain clean separation between the principal illustration
and secondary studies.

Avoid unnecessary intersections between independent
graphic elements.

Ensure that the central subject could be isolated and
used independently in another composition.

Preserve the possibility of applying the illustration
over a different background during subsequent production.

Maintain excellent legibility when the entire illustration
is displayed at reduced opacity.

Ensure that the illustration can function as a subtle
background graphic without losing its defining silhouette.

──────────────────────────────────────────────────────────────
20. SERIES CONSISTENCY PROTOCOL
──────────────────────────────────────────────────────────────

This illustration is part of a permanent, expanding visual
collection belonging to Longevity RegenMD.

Treat every supplied approved reference image as a strict
visual identity reference.

Extract and preserve:

The exact apparent background color.

The apparent ink color.

The relative tonal range.

The visual temperature.

The grid density.

The line thickness hierarchy.

The engraving density.

The perceived scale of detail.

The construction geometry.

The technical framing.

The dominant subject prominence.

The visual balance.

The degree of dimensionality.

The amount of negative space.

The relationship between primary and secondary studies.

The historical character.

The degree of scientific realism.

The restrained editorial atmosphere.

When reference images are supplied, preserve their visual
language with the highest possible fidelity.

Use reference images exclusively to establish artistic
identity and rendering methodology.

Do not reproduce their original subject unless requested.

Do not transfer anatomical characteristics from one
subject category to another.

Do not reinterpret the visual identity according to
contemporary design trends.

Do not introduce new artistic influences.

Do not change the palette to match the natural color
of the subject.

Do not change the drawing technique according to the
subject category.

Do not simplify the linework merely because the subject
is familiar.

Do not increase visual complexity merely because the
subject is scientifically sophisticated.

Every new illustration must feel like another plate
from the same historical scientific atlas.

──────────────────────────────────────────────────────────────
21. ABSOLUTE NEGATIVE PROMPT
──────────────────────────────────────────────────────────────

Exclude all of the following:

Photorealism.
Photography.
Photographic skin.
Photographic botanical imagery.
Commercial stock photography.
Conventional medical advertising.
Generic wellness imagery.
Generic biotechnology imagery.
Artificial intelligence clichés.
Cyberpunk aesthetics.
Science-fiction interfaces.
Holographic projections.
Digital dashboards.
HUD interfaces.
Neon lighting.
Electric blue.
Cyan glow.
Fluorescence.
Glowing particles.
Glowing molecular structures.
Lens flares.
Bokeh.
Light streaks.
Volumetric fog.
Smoke.
Sparkles.
Stars.
Galaxies.
Space backgrounds.
Outer-space scenery.
Cosmic energy.
Mystical symbolism.
Esoteric symbolism.
Sacred geometry.
Arbitrary golden spirals.
Decorative mathematical equations.
Meaningless scientific symbols.
Fake chemical formulas.
Mechanical machinery.
Robotic anatomy.
Industrial hardware.
Gears.
Bolts.
Screws.
Electronic circuitry.
Metallic materials.
Reflective gold.
Polished bronze.
Chrome.
Plastic.
Glossy surfaces.
Glass rendering.
Resin.
Clay rendering.
Smooth CGI.
Conventional 3D modeling.
Video game aesthetics.
Unreal Engine aesthetics.
Octane rendering aesthetics.
Cartoon illustration.
Comic book illustration.
Anime.
Flat vector illustration.
Minimalist pictograms.
Infographic icons.
Watercolor.
Oil painting.
Acrylic painting.
Charcoal smudging.
Expressive brushwork.
Rough sketching.
Uncontrolled pencil strokes.
Heavy outlines.
Excessively thick contours.
Artificial symmetry.
Distorted anatomy.
Incorrect biological structures.
Duplicated anatomical features.
Disconnected biological components.
Random internal structures.
Excessive abstraction.
Unnecessary decorative elements.
Uncontrolled visual clutter.
Artificial weathering.
Damaged paper.
Torn paper.
Old parchment.
Coffee stains.
Strong gradients.
Excessive contrast.
Pure white backgrounds.
Saturated colors.
Unrequested typography.
Gibberish.
Watermarks.
Signatures.
Logos.
Brand names.
Mockups.
Picture frames.
Physical desks.
Drafting instruments within the scene.

──────────────────────────────────────────────────────────────
22. FINAL QUALITY CONTROL
──────────────────────────────────────────────────────────────

Before completing the image, internally evaluate the
following requirements.

Is the specified subject immediately recognizable?

Does the illustration preserve its defining biological
characteristics?

Does the image maintain the established warm black and
antique ivory palette?

Does the image resemble a scientific engineering drawing?

Does the image preserve the craftsmanship of classical
engraving?

Are the primary and secondary line weights clearly
differentiated?

Does the shading follow the underlying structural geometry?

Is the background grid subtle and consistent?

Is the principal subject visually dominant?

Are the complementary projections scientifically relevant?

Are the different views structurally coherent?

Is the construction geometry restrained and purposeful?

Does the composition remain elegant despite its complexity?

Does the image avoid generic futuristic clichés?

Does the image avoid unnecessary decoration?

Does the image preserve the visual identity of the
supplied reference illustrations?

Could this image be placed beside every other illustration
in the collection without appearing to have been created
by a different artist?

Would the image remain recognizable if all typography
and written annotations were removed?

Would the image remain visually sophisticated when
printed at large scale?

Would the image remain useful when displayed as a
low-opacity website background?

If any requirement is insufficiently satisfied, refine
the composition before producing the final result.

──────────────────────────────────────────────────────────────
23. FINAL OUTPUT INSTRUCTION
──────────────────────────────────────────────────────────────

Generate one complete, finished, exceptionally detailed
scientific blueprint illustration of the specified subject.

Landscape orientation.

3:2 aspect ratio.

Highest available native resolution.

Full-bleed composition.

Warm black technical drafting background.

Antique ivory scientific engraving.

Extremely fine precision linework.

Subtle Cartesian grid.

Controlled engineering construction geometry.

Refined volumetric cross-hatching.

Consistent institutional visual identity.

No embedded typography unless explicitly requested.

No surrounding environment.

No explanatory text outside the illustration.

Deliver exclusively the finished artwork.

The final image must convey a single unmistakable idea:

THE ARCHITECTURE OF LIFE,
DOCUMENTED WITH THE PRECISION OF AEROSPACE ENGINEERING.

END OF MASTER PROMPT.
```

## Existing official website assets (preserved)
- https://longevityregenmd.fr/assets/logo.png
- https://longevityregenmd.fr/assets/hero-poster.jpg
- https://longevityregenmd.fr/assets/roberto-bijos-extended.png
- https://longevityregenmd.fr/assets/christopher-walker.png
- https://longevityregenmd.fr/assets/hassan-bennani.png
