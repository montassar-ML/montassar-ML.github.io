# Brand kit: montassar-ml.github.io

Read this before changing anything on the site.

## Goal
A computational chemist's professional home. A collaborator, PI, conference organiser or recruiter who searches the name understands within 30 seconds who Montassar T. Bouzidi is, what he works on, and where to read more. Research comes first; effects come second.

Never mention job hunting, PhD applications or "looking for positions".

## Voice
- Plain, confident, specific. First person on the home page, third person nowhere.
- Numbers and names over adjectives ("4,914 perovskite compositions", not "large-scale").
- Claims match the CV and the papers exactly. Under-review work is labelled as such.

## Typography
- One family: **STIX Two Text** (Times New Roman-style, designed for scientific publishing), fallback "Times New Roman", Times, serif.
- Type scale (desktop): hero name 64px / 600; section title 36px / 500; card title 22px / 600; body 18px / 400, line-height 1.7; small labels 15px.
- Italic is for emphasis and species names only; no all-caps labels, no letter-spaced eyebrows.
- Formulas use real subscripts (B₁₂N₁₂, ABO₃, g-C₃N₄).

## Palette
Chosen palette: **A, navy and muted gold** (picked 18 Dec 2026). Defined in `assets/css/main.scss`, block "Brand palette".

| Role | Light | Dark mode |
|---|---|---|
| Ink (body text, footer) | #14213D | #E8E4DA on #0D1524 |
| Primary (links, numbers) | #1F3A68 | #9DB8E6 |
| Accent (buttons, rules) | #A67C37; as text #7F5E25 | #D9B779 |
| Secondary text | #5C6470 | #9AA5B5 |
| Cards | #F6F3EC | #152036 |
| Hero gradient | #1F3A68 → #14213D → #0B1426, accent #D9B779 | same |

Rules:
- One dark primary for the hero and footer, one link/primary colour, one accent used sparingly (buttons, rules, highlighted atoms).
- Body text contrast at least 7:1 on the page background; accent text at least 4.5:1.
- Dark mode is the same palette at night, never a different identity.

## Spacing and layout
- 8px spacing grid. Sections 72–96px apart on desktop, 48px on phones.
- Content max width 1100px; body text column at most 46rem.
- Cards: 16px radius, 1px hairline border, no heavy shadows at rest.

## Motion
- Subtle: one animated hero (catalyst lattice), fade-up on scroll, hover lifts of 4–8px.
- The main message is readable before any animation runs.
- Everything respects `prefers-reduced-motion`.

## Images
- Research images are renders from real coordinates (ASE / pymatgen), ball-and-stick, CPK colours (H white, C grey, N blue, O red, B salmon, Ca green, In/metals as Jmol colours), correct bond lengths, soft lighting, white or very light background, 16:9.
- No generic AI-generated images, no stock photos, no garbled labels.
- Every image has alt text; images below the fold lazy-load.

## Where things live
- Home layout: `_layouts/home.liquid`; text in `_pages/about.md` and `_data/home.yml`.
- Motion: `assets/js/brand.js`. Styles: end of `assets/css/main.scss`.
- Research cards: `_projects/`; images in `assets/img/research/` (render scripts in `_render/`).
- Publications: `_bibliography/papers.bib`.
