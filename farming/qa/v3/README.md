# Syrian farming Q&A — v3 (v2 plus located pictures)

Built 2027-01-01. Same 71 entries, questions and answers as `../v2/` (unchanged, so existing answer reviews still count). v3 adds:

- `images`: located, openly licensed photos for entries where a picture helps a farmer recognise something.
- `image_status`: `has_images`, `needed_none_found` (a picture would help but no suitable one was found; `image_note` says why) or `not_needed`.
- `reference_links`: the crop cards (`../crop_cards/`) that cover the same crop.
- `needs_reviewer_check`: true when an attached image needs an expert's check.

**Still a draft.** No agronomist or vet has reviewed the answers or the pictures yet.

## Counts

- Entries with pictures: 21 (25 pictures, 20 different photos)
  - first picture from Syria: 11; from the Syrian Golan: 1; from a neighbouring country: 1
  - disease entries with a labelled photo from outside the region (added on request, 2027-01-01): 8 — 3 with a stated place outside the region, 5 with no place stated. All are marked "not from Syria" or "location unknown" and flagged for a reviewer.
- Entries where a picture would help but none was found: 22
- Entries that don't need a picture: 28

| Entry | Picture shows | Where | Licence | Reviewer check |
| --- | --- | --- | --- | --- |
| v2-001 | الصدأ الأصفر (المخطط) على ورقة قمح: بثرات صفراء برتقالية في خطوط بين العروق | place not stated (unknown) | Public domain (US government work, USDA ARS) | yes |
| v2-002 | الصدأ الأصفر (المخطط) على ورقة قمح: بثرات صفراء برتقالية في خطوط بين العروق | place not stated (unknown) | Public domain (US government work, USDA ARS) | yes (+1 more) |
| v2-003 | صدأ الساق على القمح: بثرات كبيرة حمراء بنية على الساق وغمد الورقة | place not stated (unknown) | Public domain (US government work, USDA ARS) | yes |
| v2-006 | حبوب قمح مصابة بالتفحم المغطى (السوس الأسود): كرات داكنة مملوءة بجراثيم سوداء | place not stated (unknown) | CC BY-SA 3.0 | yes |
| v2-007 | حشرة السونة البالغة | Satita, Tartus (syria) | CC BY-NC 4.0 | yes |
| v2-008 | حشرة السونة البالغة | Satita, Tartus (syria) | CC BY-NC 4.0 | yes |
| v2-009 | مستعمرة منّ على ورقة ملتفة | Al Mushannaf, As-Suwayda (syria) | CC BY-NC-ND | yes |
| v2-010 | نبات بطاطا مصاب بفيروس التفاف الأوراق: أوراق ملتفة شاحبة وقاسية | Peru and Bolivia (elsewhere) | CC BY 3.0 | yes |
| v2-011 | ورقة بطاطا مصابة باللفحة المتأخرة: بقعة داكنة منقوعة بالماء تمتد من طرف الورقة | Peckham, Colorado (elsewhere) | CC BY 3.0 US | yes |
| v2-012 | ورقة بطاطا مصابة باللفحة المتأخرة: بقعة داكنة منقوعة بالماء تمتد من طرف الورقة | Peckham, Colorado (elsewhere) | CC BY 3.0 US | yes |
| v2-014 | ذبابة ثمار الزيتون البالغة | Salkhad, As-Suwayda (syria) | CC BY-NC-ND 4.0 |  |
| v2-016 | ذبابة ثمار الزيتون البالغة | Salkhad, As-Suwayda (syria) | CC BY-NC-ND 4.0 |  |
| v2-018 | فراشة حفار ساق الزيتون البالغة (بيضاء مرقطة بالأسود) | `Ayn al Bayda, Latakia (syria) | CC BY-NC 4.0 | yes |
| v2-019 | فراشة حفار ساق الزيتون البالغة (بيضاء مرقطة بالأسود) | `Ayn al Bayda, Latakia (syria) | CC BY-NC 4.0 | yes |
| v2-036 | حقول قمح ناضجة ذهبية اللون في حوران قرب إنخل | Inkhil (أنخل), Daraa (Hauran) (syria) | CC BY-SA 4.0 |  (+1 more) |
| v2-040 | سوسة الأرز (من حشرات الحبوب المخزنة) مكبّرة | Ad Dumayr, Rif-dimashq (syria) | CC BY-NC-ND | yes |
| v2-048 | درنة بطاطا مقطوعة يظهر فيها العفن البني الناتج عن اللفحة المتأخرة | place not stated (unknown) | CC0 1.0 | yes |
| v2-065 | نبات الشمرة مزهراً | Tartus (syria) | CC BY-NC 4.0 |  |
| v2-066 | نبات الكزبرة مزهراً | `Ayn Shiqaq, Latakia (syria) | CC BY-NC 4.0 |  |
| v2-067 | أوراق الحلبة وزهرتها | Bayt Iksa, West Bank (neighbouring) | CC BY-NC 4.0 | yes (+1 more) |
| v2-069 | شجيرة القطف (الأتريبلكس) | Fiq, Quneitra (syria_golan) | CC BY-NC |  (+1 more) |

## Image fields

Same schema as the crop cards' images, so one review site page handles both: `image_id`, `kind`, `image_url` (medium size, linked from iNaturalist's open-data store, not copied), `original_url`, `image_page_url` (the photo's page), `observation_url`, `gbif_id` (when the record was checked on GBIF), `license`, `license_url`, `license_note`, `commercial_use_allowed`, `derivatives_allowed`, `creator`, `attribution` (show it with the picture), `scientific_name`, `identification` (iNaturalist quality grade: `research` = community-confirmed, `needs_id` = not yet), `lat`, `lon`, `coordinate_uncertainty_m`, `place_name`, `region`, `country`, `location_status` (`syria`, `syria_golan`, `neighbouring`, `elsewhere`, `unknown`), `location_badge` (`from_syria` / `not_from_syria` / `location_unknown`), `location_note`, `location_source`, `date_taken`, `location_confidence`, `visual_check`, `shows`, `shows_ar`, `match_confidence`, `reviewer_note`, `needs_reviewer_check`.

How the location is known: most pictures come from an iNaturalist observation with coordinates recorded by the observer. The two wheat field pictures (v2-036) come from Wikimedia Commons, where the place is named on the file page but no coordinates are given; their `location_source` says so. Coordinates are copied from the record, never inferred. Country and governorate come from the GBIF record where one was checked, otherwise from the nearest GeoNames place to the coordinates (can be wrong within a few km of a border). Golan Heights points are marked `syria_golan` and `from_syria`, with a note that the observer may list them under Israel.

Every picture was looked at before it was attached (`visual_check: done_by_claude`) and matched to the entry. Where the match is partial (for example the adult insect rather than the damage the question describes), `reviewer_note` says so.

## Disease photos from outside the region

No open photo of wheat rusts, common bunt, potato late blight or leafroll virus from Syria or its neighbours exists in the sources checked. On the project owner's decision, these entries (v2-001, 002, 003, 006, 010, 011, 012, 048) show the clearest openly licensed Wikimedia Commons photo instead, mostly USDA research photos (public domain) and university extension photos. Each is marked `elsewhere` (place stated, not in the region) or `unknown` (no place stated), and flagged so a reviewer confirms the symptom matches what Syrian farmers see. Potato early blight (v2-013) still has none.

## Licences

All pictures are Creative Commons. The two Commons wheat pictures are CC BY-SA 4.0 (commercial use allowed, share-alike). Most others are **non-commercial** (CC BY-NC, some CC BY-NC-ND, which also forbids editing the picture). They are fine for the review site and research; check `commercial_use_allowed` before any commercial product or model release, and always show `attribution`.

## Entries still without a picture

- v2-013: Potato early blight: no located open photo in the region; PlantVillage lab photos only.
- v2-021: Dubas bug on date palm: no open photo in Syria or neighbours (the entry borrows an Iraqi guide).
- v2-022: Lesser date moth: no open photo in the region.
- v2-023: Long-horned date palm stem borer: no open photo in the region.
- v2-024: Sticky traps: a generic photo would do, but no located, openly licensed one was found.
- v2-026: Water harvesting structures (V-shaped bunds): photos exist in the Mercy Corps/OCHA catalogue and ICARDA reports, licence not stated.
- v2-027: Crescent stone bunds: same as v2-026.
- v2-028: Planting pits (zai): same as v2-026.
- v2-029: Earth bunds: same as v2-026.
- v2-030: Rooftop rainwater harvesting: no located open photo found.
- v2-033: Stone check dams: same as v2-026.
- v2-034: Underground cisterns: same as v2-026.
- v2-041: Underground grain pits: no open photo found.
- v2-049: Seasonal wadi storage: same as v2-026.
- v2-055: Peste des petits ruminants: no open, located photo of sick animals; a photo of healthy goats would not help diagnosis.
- v2-059: Saffron: only one located photo in the region (south-east Turkey, Pl@ntNet, CC BY-SA) and its host could not be opened here to check it.
- v2-060: Saffron: same as v2-059.
- v2-062: Saffron: same as v2-059.
- v2-063: Anise: no located open photo in Syria or neighbours.
- v2-064: Cumin wilt: no located open photo of cumin in the region.
- v2-068: Oyster mushroom: the Syrian photos are wild mushrooms; left out so the entry's warning about wild mushrooms is not undercut.
- v2-071: Lentil: the only located photos are of a wild lentil relative (Vicia lens subsp. odemensis) in the Golan, not the cultivated crop.

See `../images/README.md` for the larger Syria image bank and the list of leads that need permission.
