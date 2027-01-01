# Syria farming image bank — v1

Built 2027-01-01 from the iNaturalist open-data export of 2026-12-27 (the full worldwide metadata, filtered here). For training and for reviewers' reference. **Identifications are the iNaturalist community's, not an expert's, and nobody has checked these photos for this project yet** (`visual_check: not_done`), except the ones attached to Q&A entries in `../qa/v3/`.

## Files

- `syria_image_bank_v1.jsonl` — 7,853 photos from 4,353 observations of 511 taxa: 4,100 inside Syria and 3,753 in the Syrian Golan. 4,982 are community-confirmed (`identification: research`).
- `neighbours_image_bank_v1.jsonl` — 11,114 photos from neighbouring countries, only for the crops, pests and diseases the Q&A and crop cards cover: IL 8,221, PS 1,238, TR 606, JO 436, LB 268, CY 224, IQ 115, EG 5, SA 1. Marked `not_from_syria`.
- `image_bank_summary_v1.csv` — photo counts per taxon and place, and how many allow commercial use.
- `datasets_checked.md` — every dataset and library looked at, with coverage, licence, quality and label reliability.
- `commons_syria_agriculture_v1.jsonl` — 62 Wikimedia Commons photos of farming in Syria (fields, ripe wheat in the Hauran, olive groves, orchards, irrigation, sheep and goats, a Nigella field in Rastan). Licences are read from each file page: CC BY-SA, CC BY, CC0 or public domain, so commercial use is allowed (share-alike for CC BY-SA). 8 have coordinates; the rest are placed in Syria by their title or category. Not yet checked photo by photo.
- `commons_candidates_outside_region.md` — openly licensed Commons photos for the gaps (wheat rusts, bunt, potato blight, saffron, cumin, anise, check dams, rainwater harvesting). They are from Europe, the US, Iran or northern Turkey, so none is attached; listed in case you decide a picture from elsewhere is acceptable.
- `leads_need_permission.md` — useful pictures that are not openly licensed (FAO, ICARDA and others), to ask permission for later.

Each row uses the same image fields as the Q&A v3 and the crop cards (see `../qa/v3/README.md`), plus `group` and `interest` (the crop, pest or disease it was selected for).

## What's in it (Syria and Syrian Golan)

By group: pests_insects 4,493, pollinators_beneficial 606, crops_trees 567, crops_spice_medicinal 567, crops_field 494, plant_diseases 420, pests_other 303, crops_vegetables 303, livestock 86, rangeland_fodder 8, mushrooms_cultivated 6

| Taxon | Group | Syria | Syrian Golan | Neighbours |
| --- | --- | --- | --- | --- |
| Coccinellidae | pests_insects | 523 | 316 | 0 |
| Chrysomelidae | pests_insects | 441 | 208 | 0 |
| Pentatomidae | pests_insects | 358 | 280 | 0 |
| Aphididae | pests_insects | 565 | 32 | 1694 |
| Apis mellifera | pollinators_beneficial | 129 | 182 | 0 |
| Daucus carota | crops_vegetables | 53 | 218 | 0 |
| Mentha | crops_spice_medicinal | 46 | 177 | 0 |
| Pieris rapae | pests_insects | 73 | 130 | 0 |
| Cicadellidae | pests_insects | 137 | 50 | 1631 |
| Bombus | pollinators_beneficial | 65 | 121 | 0 |
| Ficus carica | crops_trees | 6 | 164 | 0 |
| Cuscuta | plant_diseases | 26 | 144 | 483 |
| Capnodis | pests_insects | 117 | 48 | 240 |
| Coccoidea | pests_insects | 140 | 18 | 0 |
| Pisum sativum | crops_field | 1 | 127 | 0 |
| Dolycoris baccarum | pests_insects | 54 | 74 | 0 |
| Foeniculum vulgare | crops_spice_medicinal | 28 | 96 | 506 |
| Chrysoperla | pollinators_beneficial | 93 | 16 | 0 |
| Phelipanche | plant_diseases | 33 | 74 | 495 |
| Vicia sativa | crops_field | 21 | 84 | 0 |
| Orobanche | plant_diseases | 44 | 57 | 576 |
| Rhus coriaria | crops_spice_medicinal | 26 | 74 | 0 |
| Eurygaster | pests_insects | 35 | 61 | 228 |
| Helix | pests_other | 51 | 37 | 0 |
| Aleyrodidae | pests_insects | 86 | 1 | 333 |

Licences (Syria and Golan): CC-BY-NC 4,871, CC-BY-NC-ND 2,424, CC-BY-NC-SA 311, CC-BY 217, CC-BY-SA 25, CC0 5. Only 247 allow commercial use (CC BY, CC BY-SA, CC0). Non-commercial photos are fine for research and the review site; **check the licence before training a model you will sell or release commercially**, and keep attribution with every photo. CC BY-NC-ND photos must not be edited or cropped when shown.

## How the location is known

Coordinates come from each iNaturalist observation (recorded by the observer's phone or map pin) and are copied, never inferred. `coordinate_uncertainty_m` is the observer's stated accuracy (empty when not given; some observations are deliberately blurred by iNaturalist for protected species). Country and governorate come from the nearest GeoNames place, which can be wrong within a few kilometres of a border. Points in the Golan Heights are `syria_golan` with `location_badge: from_syria` and a note.

## Big gaps

No openly licensed, located photos were found in Syria or its neighbours for: wheat stripe, leaf and stem rust; common bunt; potato late and early blight and virus symptoms; dubas bug, lesser date moth and palm stem borer; saffron, cumin and anise crops; water harvesting structures. Cultivated crops are under-recorded on iNaturalist because people photograph wild plants more often. Photos of farmed animals are few and show no disease signs.

## How to rebuild

The build scripts are in `build/`: stream `metadata/inaturalist-open-data-latest.tar.gz` from the public `inaturalist-open-data` S3 bucket, keep observations in the box lat 29–38, lon 34–43.5, join photos, observers and taxa, then select taxa from `build/taxa_interest.json`.
