# Arabic AI Hub

Bilingual (Arabic and English) developer site for the Arabic AI catalogue: models, datasets, benchmarks, use cases, gaps to build, and quickstart code and notebooks to try each entry.

- All content lives in `src/lib/data/catalogue.json`. Add or edit entries there; every number needs a source URL.
- `npm run dev` runs it locally.
- `npm run build` writes notebooks to `static/notebooks/` and prerenders every page into `build/` (static, ready for Vercel).
- `npm run build:preview` writes a hash-routed copy into `build-preview/` that runs from any folder (used for the private preview).

Volunteer and proposal forms are placeholders that send nothing.
