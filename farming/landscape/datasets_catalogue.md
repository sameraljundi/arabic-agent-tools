# Dataset catalogue: Syrian farming AI

225 entries. Built 2027-01-01 from pages read on the web (see source_page / found_via). "unclear" means the page read did not say. Licences are as stated on those pages: check at the source before training on or redistributing anything. HDX, Zenodo, the Syrian Ministry of Agriculture site and some Lebanese, Jordanian and Turkish government sites were blocked from the research sandbox; entries that rest on search results or listings say so.

## admin_boundaries (5)

### Syrian Arab Republic - Subnational Administrative Boundaries (COD-AB, OCHA/UNCS)

- **url:** https://data.humdata.org/dataset/356a63e9-90aa-4b9c-a938-58ef24469c00
- **publisher:** OCHA Syria / UN Cartographic Section; published by OCHA FIS and HDX
- **contents:** Common Operational Dataset admin boundaries: Admin0-3 polygons (14 governorates, 62 districts, 272 sub-districts) with Arabic and English names and P-codes; Admin4 = populated places (points). ReliefWeb Response listing says the geodatabase preserves Arabic names better than the shapefile.
- **size:** unclear (listing shows 'Download + 21 more' files)
- **format:** Shapefile, geodatabase, plus other GIS formats (exact list unclear)
- **license:** unclear (HDX page not opened; not stated on BTAA mirror)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - the official humanitarian P-code boundary set for Syria; every Syria HDX table (WFP NDVI/rainfall, population, 3W) joins on these P-codes
- **quality notes:** BTAA mirror: version 02, reviewed 01 Apr 2024, valid for humanitarian use 17 Dec 2020. Boundaries are not an official legal endorsement. HDX page itself not opened (blocked). [Also described in batch 2 HDX and remote sensing: Seen on ReliefWeb Response listing (posted 20 Jul 2024); HDX page not opened.]
- **ml use:** Spatial key for the assistant: map a farmer's village/sub-district name (Arabic) to P-code, then look up rainfall/NDVI/prices/population. Used to zone-aggregate Sentinel-2/Dynamic World crop maps and tree-loss statistics per sub-district for the review site.
- **source page:** https://geo.btaa.org/catalog/356a63e9-90aa-4b9c-a938-58ef24469c00 ; https://response.reliefweb.int/whole-syria/data?page=5
- **found in batch:** 2 HDX and remote sensing

### Syrian Arab Republic: Baseline Population (Population Task Force, Admin 1-4)

- **url:** https://response.reliefweb.int/whole-syria/data?page=3
- **publisher:** Population Task Force (Syria humanitarian response)
- **contents:** Total population disaggregated by sex and age at administrative levels 1-4 (P-coded).
- **size:** unclear (listing shows no files publicly attached)
- **format:** unclear (likely XLSX)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - the humanitarian baseline population per community, needed to express farmer counts / needs per sub-district
- **quality notes:** Listing posted 4 Sep 2024 shows 'Files: None listed' - may be restricted on HDX ('by request'). Seen in listing only; HDX page not opened.
- **ml use:** Denominator for per-capita indicators (food insecurity, cropland per person) and for weighting evaluation samples by population when testing the assistant across governorates.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=3
- **found in batch:** 2 HDX and remote sensing

### Syria Subnational Population and Housing Data Tables with Administrative Boundaries (US Census Bureau)

- **url:** https://geo.btaa.org/catalog/dde592ca-bc3b-468a-9241-780396a77e17
- **publisher:** U.S. Census Bureau (via HDX; mirrored on BTAA Geoportal)
- **contents:** Geodatabase with admin 0-3 boundaries plus tables on population (2004 census; 2011, 2014, 2016 estimates), age/sex, ethnicity, housing, access to services, forced dispersion, IDP movements and people in need.
- **size:** unclear
- **format:** File geodatabase + tabular attributes
- **license:** unclear (not stated on mirror)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - pre-war census baseline useful for long-run comparisons
- **quality notes:** Posted on HDX 16 May 2023 per ReliefWeb listing; US works are often public domain but not confirmed here.
- **ml use:** Historical population baseline to contextualise agricultural change (e.g., depopulated farming sub-districts vs. abandoned cropland detected by satellite).
- **source page:** https://geo.btaa.org/catalog/dde592ca-bc3b-468a-9241-780396a77e17 ; https://response.reliefweb.int/es/whole-syria/data?page=13
- **found in batch:** 2 HDX and remote sensing

### Syrian Arab Republic - Population Counts (WorldPop gridded)

- **url:** https://response.reliefweb.int/whole-syria/data?page=14
- **publisher:** WorldPop, University of Southampton
- **contents:** Gridded population count rasters for Syria (~100 m / 1 km WorldPop products).
- **size:** unclear
- **format:** GeoTIFF
- **license:** unclear on page read (WorldPop generally CC BY 4.0 - not verified here)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - population exposure for rural areas; used by FAO's earthquake geospatial assessment
- **quality notes:** Modelled, not census; Syria population highly mobile since 2011.
- **ml use:** Mask settlements out of cropland maps; estimate how many people live near lost orchards/forest; weight sample points.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=14
- **found in batch:** 2 HDX and remote sensing

### Syrian Arab Republic: Population Density for 400m H3 Hexagons (Kontur)

- **url:** https://data.humdata.org/dataset/kontur-population-dataset
- **publisher:** Kontur
- **contents:** Vector H3 hexagons (400 m) with population counts; a companion 'Administrative Division with Aggregated Population' combines it with OSM boundaries and HASC codes.
- **size:** unclear
- **format:** Vector (GeoPackage likely; unclear)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low-medium - fine grid for rural population
- **quality notes:** Seen in ReliefWeb listing (2 Nov 2023) and BTAA record; HDX not opened.
- **ml use:** Hexagon grid is a convenient sampling frame for stratified field/tree-loss validation points.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=10 ; https://geo.btaa.org/catalog/096b5c57-ae60-415b-bbb1-6a73a5f0cac7
- **found in batch:** 2 HDX and remote sensing

## climate_weather (6)

### Syrian Arab Republic: Rainfall Indicators at Subnational Level (HDX, CHC-UCSB/WFP)

- **url:** https://response.reliefweb.int/whole-syria/data?page=0
- **publisher:** Climate Hazards Center UCSB & WFP
- **contents:** Dekadal rainfall indicators (CHIRPS-based) aggregated to Syrian sub-national units.
- **size:** Not stated
- **format:** Not stated (HDX) - not verified
- **license:** Not shown
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - ready-made rainfall series per Syrian admin unit
- **quality notes:** Listing only (HDX unreachable). [Also described in batch 2 HDX and remote sensing: CHIRPS ~5 km; sparse Syrian station data since 2011.]
- **ml use:** Rainfall context for planting/irrigation advice; evaluation of climate answers per governorate.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=0
- **found in batch:** 1 core hubs

### CHIRPS v2.0 daily precipitation (Climate Hazards Center, UCSB)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/UCSB-CHG_CHIRPS_DAILY
- **publisher:** UCSB Climate Hazards Center
- **contents:** Quasi-global (50S-50N) daily rainfall at 0.05 deg from 1981; v2 ending Dec 2026, v3 (ERA5- and IMERG-based) recommended.
- **size:** Global daily since 1981
- **format:** GeoTIFF/NetCDF; Google Earth Engine
- **license:** Public domain (copyright waived)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - standard rainfall source for Syria drought monitoring
- **quality notes:** Station density low in conflict areas; transition to v3 pending.
- **ml use:** Rainfall anomalies for planting/irrigation advice; evaluation of rainfall claims.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/UCSB-CHG_CHIRPS_DAILY
- **found in batch:** 1 core hubs

### ERA5-Land hourly reanalysis (Copernicus C3S/ECMWF)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_HOURLY?authuser=0
- **publisher:** ECMWF / Copernicus Climate Change Service
- **contents:** ~11 km hourly land variables from 1950: 2 m temperature/dewpoint, soil temperature and volumetric soil water (4 layers), evaporation components, runoff, radiation, precipitation, snow.
- **size:** Global hourly since 1950 (~3-month lag)
- **format:** NetCDF/GRIB (CDS), Google Earth Engine
- **license:** Copernicus C3S/CAMS licence (free use with attribution notice)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - frost, heat and soil moisture information for Syrian farms
- **quality notes:** Known swapped evaporation variables in GEE catalog; reanalysis not observations.
- **ml use:** Frost/heat-stress and soil-moisture context; derived agro-climatic indices for advice.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/ECMWF_ERA5_LAND_HOURLY?authuser=0
- **found in batch:** 1 core hubs

### ICARDA Meteorological reports for experiment stations in Syria (1986/87, 1987/88 seasons)

- **url:** https://repo.mel.cgiar.org/items/096bda48-0e95-4742-a8c6-41a2f02c9e7e/full
- **publisher:** ICARDA
- **contents:** Seasonal weather reports for Jindiress, Tel Hadya (wetter) and Ghrerife, Boueidar (drier) stations: moisture and temperature factors and their interaction with crop growth/yields.
- **size:** Report PDFs
- **format:** PDF
- **license:** CC BY-SA 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - historical Syrian station climate & crop-weather interactions
- **quality notes:** Old (1980s); scanned reports.
- **ml use:** Historical climate baselines; domain text on weather-crop relationships in N. Syria.
- **source page:** https://repo.mel.cgiar.org/items/096bda48-0e95-4742-a8c6-41a2f02c9e7e/full
- **found in batch:** 1 core hubs

### LARI agromet station network and early-warning alerts (LARI-LEB)

- **url:** https://apps.apple.com/us/app/id982760031
- **publisher:** LARI – Lebanese Agricultural Research Institute
- **contents:** ~60 automated Pessl stations across Lebanon (GPRS); 3-day agriculture forecasts, frost/hail/rain/wind warnings, pest and disease alerts, irrigation guidance, rainfall totals from 11 manual gauges; delivered via app (SMS 2008-2015).
- **size:** ~60 stations
- **format:** App notifications; no open archive found
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Medium-high – Bekaa stations near Syrian border; alert texts are a template for Arabic pest/frost alerts.
- **quality notes:** Report notes some stations poorly sited; forecasts not geo-specific per 2020 study.
- **ml use:** Alert-message templates; possible historical station data via partnership.
- **source page:** https://www.researchgate.net/publication/354630632_Early_Warning_System_Assessment_Report
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### MGM agricultural meteorology products (frost warnings, phenology, sowing time, ETo, chilling calculator)

- **url:** https://www.mgm.gov.tr/tarim/zdus.aspx
- **publisher:** Turkish State Meteorological Service (MGM)
- **contents:** Agricultural frost warning system (ZDUS), agricultural weather forecasts, phenology normal maps, harvest-time forecast, suitable sowing time, reference ET, chilling requirement (BİSİP), THI, monthly agromet bulletin.
- **size:** National coverage
- **format:** Web maps, PDF bulletins
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Medium-high – border-province forecasts relevant to NW/NE Syria; tool designs transferable.
- **quality notes:** Official.
- **ml use:** Agromet features for alerts; templates for frost/chilling advice.
- **source page:** https://www.mgm.gov.tr/tarim/zdus.aspx
- **found in batch:** 3 Lebanon Jordan Turkey and regional

## crop_statistics (15)

### FAOSTAT (Syria country data: crops & livestock production, land use, prices, trade)

- **url:** https://www.fao.org/faostat/
- **publisher:** FAO
- **contents:** Global agricultural statistics for every country mostly from 1961: crop/livestock production, area, yield, trade, food balances, land use, prices, emissions; includes Syria. 69 bulk-download domains; flagged FAO estimates where official data missing.
- **size:** Crops & livestock bulk file ~34 MB zipped (global)
- **format:** CSV (zip per domain), API
- **license:** CC BY 4.0 (unless dataset metadata says otherwise) + FAO additional terms (no use to promote a commercial enterprise; no implied endorsement; some third-party data restricted)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - longest consistent time series of Syrian crop area/production/yield
- **quality notes:** Syria figures after 2011 often FAO estimates (flagged); national-level only.
- **ml use:** Ground truth for numeric QA ('average olive yield in Syria'); tool/table retrieval; evaluation of hallucinated statistics.
- **source page:** https://datahub.io/commons/faostat ; https://www.fao.org/contact-us/terms/db-terms-of-use
- **found in batch:** 1 core hubs

### FEWS NET Data Explorer - Syria crop production data (Ministry of Agriculture figures, admin 1-4)

- **url:** https://help.fews.net/fde/v3/syria-country-book
- **publisher:** FEWS NET
- **contents:** Official MOAAR crop data re-aligned to Sep-Aug cropping year; major crops wheat, sorghum, barley, maize, beans; seasonal potato, sugar beet, tomato; reporting units governorate/district/sub-district/village; historical special entities (Euphrates Basin admin 1982-2002, Assad Estates 1995-2002).
- **size:** Not stated
- **format:** Data Explorer web/API (formats not stated on page)
- **license:** FEWS NET Data Usage Policy (not reproduced on page)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - sub-national official crop production series for Syria
- **quality notes:** Page states 'no information is available on the methodology used in Syrian crop production estimates'. Prices/IPC data exist in FDE but not described on the page read.
- **ml use:** Structured sub-national yield/production for grounding and evaluation; crop calendar/season definitions.
- **source page:** https://help.fews.net/fde/v3/syria-country-book
- **found in batch:** 1 core hubs

### Syria Ministry of Agriculture and Agrarian Reform - Annual Agricultural Statistical Abstract (المجموعة الإحصائية الزراعية) 2021, 2022, 2023

- **url:** https://moaar.gov.sy/moaar/storage/app/public/attachments/articles/المجموعة-الاحصائية2023-tK5CMk.pdf
- **publisher:** Ministry of Agriculture and Agrarian Reform (MOAAR), Syria
- **contents:** Annual agricultural statistical abstracts (PDF files for 2021, 2022 and 2023 appear in search results on moaar.gov.sy). Historical editions (e.g. 2000, 220 pages, Directorate of Planning and Statistics, Damascus) cover plant production, animal production, land use, costs, prices, crop yield, rainwater.
- **size:** Not read (current PDFs could not be fetched); 2000 edition 220 pages
- **format:** PDF (Arabic)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - the primary official source of governorate-level Syrian crop statistics, in Arabic
- **quality notes:** Contents of 2021-2023 PDFs NOT verified (site unreachable from this environment); historical description from AGRIS record. Tables will need PDF table extraction.
- **ml use:** Arabic-language numeric grounding; extraction into structured tables for QA; Arabic terminology for crops/units.
- **source page:** Search results listing moaar.gov.sy PDFs; https://agris.fao.org/search/en/records/647237d7e17b74d2224ee14c
- **found in batch:** 1 core hubs

### Central Bureau of Statistics / MOAAR historical annual agricultural statistical abstracts (AGRIS records)

- **url:** https://agris.fao.org/search/en/records/647237d7e17b74d2224ee14c
- **publisher:** Directorate of Planning and Statistics, Damascus (indexed by FAO AGRIS)
- **contents:** Bibliographic records for Syrian annual agricultural statistical abstracts (e.g. 2000 edition: 220 pp, tables & graphs on plant/animal production, land use, costs, prices, yield, rainwater; also 1988, 1997 editions and CBS Statistical Abstract 2005).
- **size:** 220 pages (2000 edition)
- **format:** Print/non-conventional document (Arabic); AGRIS metadata only
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - historical baseline statistics; full text availability unclear
- **quality notes:** Metadata only; full text likely requires library access.
- **ml use:** Historical baselines for long-term trend questions if digitized.
- **source page:** https://agris.fao.org/search/en/records/647237d7e17b74d2224ee14c
- **found in batch:** 1 core hubs

### AOAD Arab Agricultural Statistics Yearbook (Vol. 43, 2023)

- **url:** https://aoad.org/ASSY43/intro.pdf
- **publisher:** Arab Organization for Agricultural Development (AOAD)
- **contents:** 10 sections: population/GDP, monthly & annual rainfall, plant production (area, yield), animal/poultry/fish production, inputs (machinery, fertilizer, loans), imports/exports, commodity balances & food gap, intra-Arab trade; data from national statistics agencies and agriculture ministries of Arab countries.
- **size:** Yearbook (page count not stated)
- **format:** PDF (Arabic, English cover title)
- **license:** Free of charge via aoad.org; no formal license stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - regional Arabic-language statistics including Arab countries (Syria not explicitly named on intro page)
- **quality notes:** Arabic tables; useful for Arabic agricultural statistical vocabulary and regional comparisons. [Also described in batch 3 Lebanon Jordan Turkey and regional: National-reported data; possible gaps for Syria post-2011.]
- **ml use:** Arabic numeric QA; terminology mining; regional comparison questions.
- **source page:** https://aoad.org/ASSY43/intro.pdf
- **found in batch:** 1 core hubs

### ICARDA MELDATA: El Bab Project - common vetch in crop rotation survey (Syrian wheat/barley/vetch production 1961-2002)

- **url:** https://gender.cgiar.org/publications/el-bab-project-introduction-common-vetch-crop-rotation-el-bab-survey-2000
- **publisher:** ICARDA (MELDATA)
- **contents:** Syrian agricultural production data for wheat, barley and vetches 1961-2002: seed quantities, harvested area, yields, total production; El-Bab (Aleppo) survey 2000.
- **size:** Not stated
- **format:** Tabular dataset
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - historical Syrian rotation/production data
- **quality notes:** Sparse metadata.
- **ml use:** Historical context for rotation (vetch-wheat) advice.
- **source page:** https://gender.cgiar.org/publications/el-bab-project-introduction-common-vetch-crop-rotation-el-bab-survey-2000
- **found in batch:** 1 core hubs

### Syrian Arab Republic - Food Prices and Food Security & Nutrition Indicators (FAOSTAT mirror on HDX)

- **url:** https://response.reliefweb.int/whole-syria/data?page=1
- **publisher:** FAOSTAT (via HDX)
- **contents:** Two HDX datasets: (1) Food Security and Nutrition Indicators; (2) Food Prices - consumer price indices, deflators, exchange rates and producer prices, drawn from the FAOSTAT bulk service.
- **size:** unclear ('Download + 1/4 more')
- **format:** CSV
- **license:** unclear on pages read (FAOSTAT data are generally CC BY 4.0 - not verified here)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - national producer prices for Syrian crops
- **quality notes:** National level only; Syrian official data gaps after 2011.
- **ml use:** Factual grounding for producer-price questions; reviewers can check answers against FAOSTAT values.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=1
- **found in batch:** 2 HDX and remote sensing

### World Bank Agriculture and Rural Development Indicators for Syrian Arab Republic (HDX)

- **url:** https://data.humdata.org/dataset/world-bank-agriculture-and-rural-development-indicators-for-syrian-arab-republic
- **publisher:** World Bank (via HDX)
- **contents:** WDI agriculture indicators for Syria (agricultural land, arable land, cereal yield, irrigated land, rural population, fertilizer use etc.). Sister HDX sets: Environment, Climate Change, Combined indicators.
- **size:** unclear
- **format:** CSV
- **license:** unclear on pages read (World Bank WDI is usually CC BY 4.0 - not verified here)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - national time series
- **quality notes:** Many series stop around 2011-2015 for Syria.
- **ml use:** Background facts for the assistant and for reviewer reference answers (e.g., share of irrigated land).
- **source page:** https://response.reliefweb.int/whole-syria/data?page=6 ; https://response.reliefweb.int/whole-syria/data?page=8
- **found in batch:** 2 HDX and remote sensing

### EuroCrops v2.0 - harmonised EU parcel crop declarations (HCAT4), incl. Spain, Portugal, Italy (Tuscany)

- **url:** https://jeodpp.jrc.ec.europa.eu/ftp/jrcopendata/DRLL/EuroCropsV2/
- **publisher:** European Commission JRC / EuroCrops team
- **contents:** ~47 million parcels (~21 Mha) from 18 paying agencies, multi-year 2008-2023 (>=3 consecutive years each incl. 2021), HCAT4 crop classes incl. permanent crops (orchards, citrus, vineyards), linked to Eurostat/LUCAS/Copernicus HRL.
- **size:** GeoParquet per country/year (total size not stated)
- **format:** GeoParquet
- **license:** not stated in preprint (article CC BY 4.0); EuroCrops v1 on Zenodo 6866846
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low-medium - no Syria data, but Mediterranean parcels (Spain, Portugal, Italy) give large volumes of labelled wheat, barley and permanent-crop parcels for transfer learning; olive class presence not confirmed in text read
- **quality notes:** Farmer declarations, not field-checked labels.
- **ml use:** Pretrain Sentinel-2 crop-type and orchard models on Mediterranean parcels, then adapt to Syria with few local labels.
- **source page:** https://essd.copernicus.org/preprints/essd-2025-752/essd-2025-752.pdf ; https://arxiv.org/pdf/2210.07178
- **found in batch:** 2 HDX and remote sensing

### Lebanon agricultural statistics (annual surveys 2006-07, 2008-09; 2010 agricultural census; wholesale prices 2020)

- **url:** https://www.agriculture.gov.lb/Statistics-and-Studies
- **publisher:** Ministry of Agriculture, Lebanon
- **contents:** Sample-survey estimates of areas, production, livestock (2 PDF editions); comprehensive agricultural census 2010; weekly wholesale fruit/vegetable and broiler retail price PDFs (Apr–May 2020 only); agricultural atlas (web viewer).
- **size:** Few PDFs
- **format:** PDF, HTML atlas
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Low-medium – comparative yields/areas for neighbouring Bekaa/Akkar.
- **quality notes:** Outdated (latest survey 2009; prices 2020).
- **ml use:** Background context only.
- **source page:** https://www.agriculture.gov.lb/Statistics-and-Studies/Annual-Agricultural-Statistics
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Jordan central market prices and quantities (Amman, Zarqa) – monthly market reports

- **url:** https://opendata.gov.jo/dataset/MIGRATED-147-2018
- **publisher:** Ministry of Agriculture, Jordan
- **contents:** Prices and quantities of vegetables and fresh fruits arriving at Amman central market (monthly files), and Zarqa market 2020 dataset.
- **size:** Monthly XLS files
- **format:** XLS
- **license:** Open Jordanian License
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** Medium – regional price reference; Syrian produce trades via Jaber/Nassib crossing.
- **quality notes:** Openness rating 2; fragmented by month/year.
- **ml use:** Price context; not core.
- **source page:** https://www.opendata.gov.jo/dataset/prices-and-quantities-of-fresh-fruits-coming-to-the-zarqa-market-during-year-2020-711-2020
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Jordan crop and vegetable area, yield and production by year (open data)

- **url:** https://opendata.gov.jo/en/dataset/area-and-average-yield-and-production-of-vegetables-797-2019/resource/e4991b68-133b-4a85-8809-fe20271ec681
- **publisher:** Jordan Open Data Portal (publisher not named on resource page)
- **contents:** Cultivated area and average yield/production of crops and vegetables by year; companion dataset on irrigated and non-irrigated areas.
- **size:** ~10 KiB XLS
- **format:** XLS
- **license:** Open Jordanian License
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** Low-medium – benchmark yields for comparable rainfed/irrigated systems.
- **quality notes:** Years not stated.
- **ml use:** Yield benchmarks for answers.
- **source page:** https://opendata.gov.jo/en/dataset/MIGRATED-796-2019
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### UNDP Kurdistan Region agricultural study 2019 (with KRSO crop statistics 2007-2017)

- **url:** https://info.undp.org/docs/pdc/Documents/IRQ/Agricultural Study -KRI 2019.pdf
- **publisher:** UNDP Iraq
- **contents:** Wheat, barley, rice, maize, sunflower, chickpea, lentil, fruit area/production/yield series 2007-2017 (KRSO), weather 2012-2018, seed system, research/extension institutions, water use surveys.
- **size:** ~120k characters PDF
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Medium-high for NE Syria (shared agro-ecology).
- **quality notes:** Report notes internal inconsistencies in some figures.
- **ml use:** Context and benchmarks for NE Syria answers.
- **source page:** https://info.undp.org/docs/pdc/Documents/IRQ/Agricultural Study -KRI 2019.pdf
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### TurkStat MEDAS crop production statistics by province/district (2004–present)

- **url:** https://data.tuik.gov.tr/
- **publisher:** Turkish Statistical Institute (TÜİK)
- **contents:** Sown/harvested area and production per crop (wheat, barley, lentil, chickpea, cotton, pistachio, olive, vegetables, fruits) at NUTS1-4 incl. 81 provinces and districts; agricultural year Oct–Sep.
- **size:** Thousands of crop×province×year series
- **format:** Online report builder; CSV/XLS
- **license:** Free online (licence terms not checked)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Medium-high – border provinces as yield benchmarks for northern Syria.
- **quality notes:** Official; area in decares.
- **ml use:** Yield benchmark lookups; regional context.
- **source page:** https://help.fews.net/fde/v3/turkey-turkiye-country-book
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### TEPGE product market reports (pistachio, etc.)

- **url:** https://arastirma.tarimorman.gov.tr/tepge/Belgeler/PDF%20Tarım%20Ürünleri%20Piyasaları/2024-Temmuz%20Tarım%20Ürünleri%20Raporu/AntepfıstığıTarım%20Ürünleri%20Piyasaları%20Raporu%20Temmuz-2024-v4.pdf
- **publisher:** TEPGE, Türkiye Ministry of Agriculture and Forestry
- **contents:** Periodic per-product bulletins: Türkiye area/production and provincial shares, producer prices, supports, supply-demand balance, world production/trade with partner-country shares (Syria listed).
- **size:** Many products × periodic editions
- **format:** PDF (Turkish)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Medium – cross-border market context.
- **quality notes:** Short, official.
- **ml use:** Market context answers.
- **source page:** https://arastirma.tarimorman.gov.tr/tepge/Belgeler/PDF%20Tarım%20Ürünleri%20Piyasaları/2022-Ocak%20Tarım%20Ürünleri%20Raporı/Antep%20Fıstığı,%20Ocak-2022%20Tarım%20Ürünleri%20Piyasa%20Raporu--+.pdf
- **found in batch:** 3 Lebanon Jordan Turkey and regional

## extension_publications (35)

### MOAAR Syria: Guide to Wheat Varieties in Syria (دليل أصناف القمح في سورية)

- **url:** https://www.moaar.gov.sy/moaar/storage/app/public/attachments/articles/دليل-أصناف-القمح-في-سورية-DwdyoK.pdf
- **publisher:** Ministry of Agriculture and Agrarian Reform (MOAAR), Syria
- **contents:** Ministry guide to Syrian wheat varieties (title from search result; two PDF versions listed).
- **size:** Not read
- **format:** PDF (Arabic)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Syrian-specific variety recommendations in Arabic
- **quality notes:** Content NOT verified - PDF could not be fetched from this environment; listed only from search results. Check permission before redistribution.
- **ml use:** RAG source for variety questions (durum vs bread wheat, zones); evaluation items on local varieties.
- **source page:** Search result (moaar.gov.sy)
- **found in batch:** 1 core hubs

### ICARDA MEL repository - Arabic-language technical bulletins, manuals and farmer guides

- **url:** https://repo.mel.cgiar.org/items/85feb48a-e4d4-42be-9f79-b663aceb4a7f/full
- **publisher:** ICARDA
- **contents:** Repository of ICARDA outputs incl. Arabic items, e.g. 'التعقيم الشمسي للتربة الزراعية في البيوت المحمية - نشرة فنية' (Solar soil sterilization in greenhouses, Syria, 2001, CC BY-SA 4.0); bilingual brochures on climate adaptation (CC BY-NC 4.0); farmer guides on cactus cultivation, raised-bed planting, on-farm trial design.
- **size:** Many items (count not stated)
- **format:** PDF
- **license:** Per item: seen CC BY-SA 4.0 and CC BY-NC 4.0
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** high - Arabic extension content written for Syria/dry areas by ICARDA (formerly Aleppo-based)
- **quality notes:** Licenses vary by item; older scanned PDFs need OCR.
- **ml use:** Core Arabic RAG corpus; seed for synthetic Arabic Q&A generation; evaluation references.
- **source page:** https://repo.mel.cgiar.org/items/85feb48a-e4d4-42be-9f79-b663aceb4a7f/full ; https://repo.mel.cgiar.org/items/35db344a-3a88-463d-a982-a1184ad05ca4/full
- **found in batch:** 1 core hubs

### ICARDA: Wheat and barley seed system in Syria - diversity of varieties and landraces (Bishaw et al. 2015)

- **url:** https://repo.mel.cgiar.org/items/93894d06-8994-4c49-af4b-941b899538cc/full
- **publisher:** ICARDA / Int. J. Plant Production
- **contents:** Farm surveys of wheat and barley variety diversity in Syria: few dominant wheat varieties, single barley landrace dominating NE Syria, old varieties; agronomic/morphological trait variation.
- **size:** Journal article
- **format:** PDF
- **license:** CC BY-NC 4.0
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** high - Syrian seed system and variety knowledge
- **quality notes:** Peer-reviewed; 2015.
- **ml use:** RAG grounding for variety/seed questions.
- **source page:** https://repo.mel.cgiar.org/items/93894d06-8994-4c49-af4b-941b899538cc/full
- **found in batch:** 1 core hubs

### FAO AFRAS (Arab Forum for Rural Advisory Services) knowledge resources incl. Syria country brief

- **url:** https://www.fao.org/platforms/afras/knowledge-resources/en
- **publisher:** FAO / AFRAS
- **contents:** Thematic briefs (digital advisory, climate-smart agriculture, fragile contexts) and 15 country briefs on advisory/extension systems incl. Syria.
- **size:** 20+ publications
- **format:** PDF via FAO OKR
- **license:** Not stated (© FAO)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - describes Syria's extension system; useful for designing the assistant
- **quality notes:** English titles on listing page.
- **ml use:** Background for product design; limited training value.
- **source page:** https://www.fao.org/platforms/afras/knowledge-resources/en
- **found in batch:** 1 core hubs

### FAO AGRIS open data set (bibliographic records incl. Arabic-language and Syrian records)

- **url:** https://aims.fao.org/ar/news/fao-releases-agris-open-data-set-enhance-global-access-agricultural-knowledge
- **publisher:** FAO
- **contents:** Over 13 million AGRIS bibliographic records (about half the database) with links to full texts; includes Arabic records and Syrian grey literature (e.g. ICARDA MELDATA, Syrian statistical abstracts).
- **size:** 13M+ records
- **format:** Dublin Core / W3C DCAT metadata (download format not stated)
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - discovery layer for Syrian/Arabic agricultural literature
- **quality notes:** Metadata/abstracts only; full texts have own licenses.
- **ml use:** Build Arabic/Syria-filtered retrieval corpus of abstracts; find documents to license.
- **source page:** https://aims.fao.org/ar/news/fao-releases-agris-open-data-set-enhance-global-access-agricultural-knowledge
- **found in batch:** 1 core hubs

### Lebanon MoA plant-protection and GAP farmer guides (Arabic)

- **url:** https://www.agriculture.gov.lb/Subjects/Plant-Resources/plant-protection-publications
- **publisher:** Ministry of Agriculture, Lebanon
- **contents:** 32 downloadable guides/leaflets in Arabic: field guides for tomato and cucumber; GAP farmer guides for citrus, apple, cherry, peach/nectarine, table grapes, avocado, custard apple; wheat extension leaflet; potato IPM programme; olive/olive-oil GAP chain; onion, lettuce, almond, apricot, strawberry, potato, mushroom; Sunn pest (حشرة السونة); red palm weevil IPM; Tuta absoluta; Xylella fastidiosa; safe pesticide use; pesticide effects on natural enemies (apple, grape); beekeeper's guide; sustainable agriculture guide for farmers; EU phytosanitary export guide (cherry).
- **size:** 32 documents
- **format:** PDF downloads (per page 'download file')
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – same crops, pests (Sunn pest, Tuta, red palm weevil) and Levantine Arabic terminology as Syria.
- **quality notes:** Official ministry material; some older. Need to check dates of each PDF.
- **ml use:** RAG knowledge base for Arabic answers; generate Q&A pairs for fine-tuning; terminology glossary; reviewer reference.
- **source page:** https://www.agriculture.gov.lb/Subjects/Plant-Resources/plant-protection-publications
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Lebanon MoA distance-extension videos (Arabic)

- **url:** https://www.agriculture.gov.lb/Subjects/Education-and-Extension/Extension/Distance-Extension
- **publisher:** Ministry of Agriculture, Lebanon
- **contents:** 15 Arabic YouTube videos: olive orchard care, pre-flowering practices, copper spray on olives, olive peacock spot, tomato/cucumber greenhouse planting, seedling trays, watermelon field prep, drip irrigation, pruning fruit trees, fig, radish, composting, livestock biosecurity, backyard poultry.
- **size:** 15 videos
- **format:** YouTube embeds
- **license:** Not stated (YouTube standard)
- **commercial reuse:** unclear
- **redistribution:** no
- **syria relevance:** High – Levantine dialect speech on Syrian crops.
- **quality notes:** Short practical videos.
- **ml use:** Speech-to-text for Levantine agricultural ASR/dialect data; transcripts as RAG content.
- **source page:** https://www.agriculture.gov.lb/Subjects/Education-and-Extension/Extension/Distance-Extension
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Jordan MoA 'Agricultural warnings and guidance' (التحذيرات والارشادات الزراعية) open dataset

- **url:** https://opendata.gov.jo/en/dataset/agricultural-warnings-183-2018/resource/2d149aef-9e0c-42d9-bef2-e94d7b67f5b6
- **publisher:** Ministry of Agriculture, Jordan via Jordan Open Data Portal
- **contents:** Agricultural warnings and guidance; 24 unlabeled columns in data dictionary; parent dataset 'Ministry of Agriculture' (agricultural guidance) has 11 resources.
- **size:** 12.3 KiB XLSX (this resource); 11 resources in parent dataset
- **format:** XLSX
- **license:** Open Jordanian License
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** Medium – Arabic advisory text for same climate; small.
- **quality notes:** Created 2018, updated 2025 (metadata); structure undocumented.
- **ml use:** Seed examples of Arabic advisory/alert phrasing.
- **source page:** https://www.opendata.gov.jo/en/dataset/metadata/ministry-of-agriculture-136-2019
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### FAO DSP Jordan 'Ma' Al Muzare'' crop calendar (47 crops) and Expert-to-Farmer forum

- **url:** https://www.fao.org/digital-services/country-cases/en
- **publisher:** FAO with NARC Jordan
- **contents:** Crop calendar for 47 crops; harvest & post-harvest guidance (packaging, storage, transport, disorders); animal husbandry; farmer questions answered by government-appointed experts.
- **size:** 47 crop calendars; forum size unclear
- **format:** Mobile app content (Arabic, English)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – Jordanian crops and seasons closely match southern Syria; forum Q&A would be rare real farmer Arabic Q&A.
- **quality notes:** Expert-vetted content; access requires FAO/NARC agreement. [Also described in batch 3 Lebanon Jordan Turkey and regional: Trilingual including Kurdish – rare.]
- **ml use:** Crop-calendar grounding; farmer Q&A pairs for fine-tuning/evaluation if obtainable.
- **source page:** https://www.fao.org/digital-services/country-cases/en
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### DOAJ-indexed Arabic-language agricultural journals (open licences)

- **url:** https://doaj.org/api/search/journals/Arabic%20agriculture?pageSize=50
- **publisher:** Various (Egyptian, Iraqi, Syrian universities; Union of Arab Universities; Iraqi MoA)
- **contents:** 28 journals publishing in Arabic+English, most CC BY: e.g. Damascus University Journal of Agriculture Sciences (CC BY-NC-SA, SY), Iraqi Journal of Agricultural Research (MoA Iraq, CC BY), Anbar Journal of Agricultural Sciences (CC BY), Al-Qadisiyah Journal for Agriculture Sciences (CC BY), Arab Universities Journal of Agricultural Sciences (CC BY-NC-SA), Journal of Plant Protection and Pathology (Mansoura, CC BY), Egyptian Journal of Agricultural Research (CC BY-NC-SA), Journal of Desert and Environmental Agriculture (CC BY).
- **size:** 28 journals; thousands of articles
- **format:** OJS/EKB journal sites, PDF articles
- **license:** Per journal: mostly CC BY; some CC BY-NC-SA / BY-NC / BY-NC-ND
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** High – Arabic scientific agronomy text; Iraqi and Syrian journals cover same crops/pests.
- **quality notes:** Research papers, not farmer-level; CC BY ones are the cleanest licensing for training. Check each journal's licence.
- **ml use:** Arabic agricultural-domain pretraining corpus; terminology; RAG for expert-level answers and reviewer references.
- **source page:** https://doaj.org/
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### ASPP Arabic pest and disease brochures

- **url:** https://asplantprotection.org/%d8%a8%d8%b1%d9%88%d8%b4%d9%88%d8%b1%d8%a7%d8%aa-%d8%a7%d9%84%d8%ac%d9%85%d8%b9%d9%8a%d8%a9/
- **publisher:** Arab Society for Plant Protection
- **contents:** 14 brochures (17 PDFs): olive psyllid, olive leaf weevil, olive bark beetle, olive scale insects, broad mite, Medfly and other fruit flies, cereal leaf miner, wheat Fusarium head blight/crown rot, chickpea Fusarium wilt (Syria), palm heart rot, flat-headed borers, Cryptolaemus predator, Nysius on date palm.
- **size:** 17 PDFs
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – olive and cereal pests central to Syria.
- **quality notes:** Recent (2025-2026) and expert-written.
- **ml use:** RAG; Q&A generation; reviewer reference.
- **source page:** https://asplantprotection.org/
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Arab Journal of Arid Environments (AAE) – ACSAD

- **url:** https://acsad.org/en/?p=17460
- **publisher:** ACSAD (Arab Center for the Studies of Arid Zones and Dry Lands)
- **contents:** Twice-yearly refereed journal; mostly Arabic articles with bilingual abstracts (e.g. Vol 16 No 1, June 2023: 19 articles – Syrian coast biogas adoption, spinach salinity/humic acid, wheat conservation tillage, cotton bacterial blight, fruit flies on safflower, saffron). Volumes to at least 16 (2024-25).
- **size:** 16+ volumes
- **format:** Whole-issue PDFs on acsad.org; article pages on AARU Digital Commons
- **license:** Journal page: CC BY-NC-SA 4.0; issue PDF: 'All rights reserved' (conflicting)
- **commercial reuse:** no
- **redistribution:** unclear
- **syria relevance:** Very high – Damascus-based, many Syrian field trials in Arabic.
- **quality notes:** Academic quality variable; Arabic full text valuable. [Also described in batch 4 Arabic text corpora: Bilingual titles; PDFs text-based (some may be scanned); whole-issue PDFs need splitting]
- **ml use:** Arabic agronomy corpus; RAG for dryland practices; reviewer reference.
- **source page:** https://digitalcommons.aaru.edu.jo/aae
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Pistachio Research Institute project summaries book (2016)

- **url:** https://arastirma.tarimorman.gov.tr/afistik/Belgeler/Taranan%20yay%C4%B1nlar/ARA%C5%9ETIRMA%20PROJELER%C4%B0%20%C3%96ZET%20K%C4%B0TABI.pdf
- **publisher:** Pistachio Research Institute, Gaziantep
- **contents:** Abstracts of dozens of projects (of >90 completed): pistachio irrigation (ET-based), fertilisation norms, pollination, rootstocks, cultivars, pests (fruit moth, Capnodis, Eurytoma plotnikovi, Thaumetopoea solitaria), post-harvest/aflatoxin; also grape, olive, fig, pomegranate, almond.
- **size:** ~120k characters
- **format:** Scanned PDF with OCR (Turkish, garbled)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high for Aleppo/Hama/Idlib pistachio.
- **quality notes:** OCR quality poor.
- **ml use:** Domain knowledge for pistachio answers after translation.
- **source page:** https://arastirma.tarimorman.gov.tr/afistik/Menu/50/Yayinlar
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Harran Journal of Agriculture and Food Sciences archive

- **url:** https://dergipark.org.tr/tr/pub/harranziraat
- **publisher:** Harran University
- **contents:** Research articles since 1997 (free from 2010) on horticulture, field crops, plant protection, soil, irrigation for the Harran plain/Şanlıurfa.
- **size:** ~27 years, quarterly
- **format:** PDF (English)
- **license:** CC BY-NC 4.0 (from 2018/2)
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** High – same irrigated Jazira-type systems across border.
- **quality notes:** Peer reviewed.
- **ml use:** Domain reference; non-commercial licence limits training use.
- **source page:** https://dergipark.org.tr/tr/pub/harranziraat
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### CIHEAM 'The olive oil sector in Syria' (Options Méditerranéennes volume)

- **url:** https://om.ciheam.org/option.php?IDOM=374
- **publisher:** CIHEAM (Bari)
- **contents:** 13 chapters: sector overview and strategy, olive orchard protection/phytosanitary appraisal, integrated management techniques, pruning, harvesting in Syria, oil quality of Syrian germplasm, quality control, table olives, oil mills, by-product recovery, nursery phytosanitary aspects, olive road in Idleb.
- **size:** ~150 pages, 13 PDFs
- **format:** PDF (English); printed Arabic version exists
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – Syria-specific olive extension content.
- **quality notes:** Date not on page; pre-2011 project era likely.
- **ml use:** RAG for olive answers; reviewer reference; ask CIHEAM for Arabic edition.
- **source page:** https://www.iamb.ciheam.org/news-events/ciheam-bari-and-syria-agricultural-cooperation-restarts-with-olive-oil-and-wheat/
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Iraqi agricultural journals on IASJ (CC BY subset)

- **url:** https://www.iasj.net/iasj/journals
- **publisher:** Iraqi universities and Ministry of Agriculture via IASJ
- **contents:** ~22 agriculture journals among 416 hosted: Anbar J. Agric. Sci. (CC BY 4.0), Iraqi J. Agricultural Sciences (Univ. Baghdad, since 1966, CC BY 4.0), Iraqi J. Agricultural Research (MoA, since 1996, CC BY 4.0), Basrah, Tikrit, Diyala, Kufa, Kirkuk, Al-Qadisiyah, Kerbala journals; Arabic and English articles.
- **size:** Thousands of articles
- **format:** PDF via OJS/IASJ
- **license:** Mixed; several CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** High – Tigris/Euphrates crops, date palm, wheat, barley; Arabic text.
- **quality notes:** Variable research quality; CC BY journals cleanest for training.
- **ml use:** Large Arabic agricultural pretraining/RAG corpus (filter to CC BY journals).
- **source page:** https://www.jcoagri.uobaghdad.edu.iq/index.php/intro/about
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### FAO Crop Calendar (multilingual incl. Arabic; Jordan NARC partner)

- **url:** https://cropcalendar.apps.fao.org/
- **publisher:** FAO
- **contents:** Planting/sowing/harvest periods and crop cycles by country and agro-ecological zone for 100+ crops in 80+ countries; 6 UN languages incl. Arabic; export for offline use; Jordan NARC listed as partner.
- **size:** 100+ crops × 80+ countries
- **format:** Web app with export
- **license:** Free, no registration (licence not stated)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High if Syria/neighbours covered (Syria coverage not confirmed).
- **quality notes:** Validated by national authorities.
- **ml use:** Structured sowing-date lookup tool for the assistant.
- **source page:** https://agritechobservatory.review.fao.org/crop-calendar
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### FAO Syria crisis crop calendar

- **url:** https://www.fao.org/fileadmin/user_upload/emergencies/docs/1_Syria%20crisis%20crop%20calendar.pdf
- **publisher:** FAO Emergencies
- **contents:** Sowing/mid-season/harvest calendar for ~30 Syrian crops: wheat, barley, cotton, tobacco, chickpea, lentil, peas, potato, tomato (incl. protected), cucumber, eggplant, okra, molokhia, squash, onion, garlic, watermelon, sugar beet, cumin, coriander, olive, pistachio, grapes, apple, apricot, citrus, pear, peanut, sesame.
- **size:** 1 chart
- **format:** PDF chart
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – Syria-specific.
- **quality notes:** Undated; month markers are graphical.
- **ml use:** Digitise into crop-calendar table for grounding.
- **source page:** https://www.fao.org/fileadmin/user_upload/emergencies/docs/1_Syria%20crisis%20crop%20calendar.pdf
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### ACSAD Arabic publications shelf (camel encyclopedia, parasite atlas, pasture plant atlas, fig, medicinal plants, small ruminants & climate, seed guides)

- **url:** https://acsad.org/?p=3180
- **publisher:** Arab Center for the Studies of Arid Zones and Dry Lands (ACSAD)
- **contents:** Arabic PDFs: Encyclopedia of camel breeding and diseases (2 parts), Atlas of medicinal & aromatic plants, Study of climate change effects on small ruminants, Fig tree in Arab countries, Disease mapping in some regions of Syria, Technical guide to wheat seed production (دليل الأسس الفنية للبذار), Seed multiplication guide (دليل إكثار البذور), Sorghum cultivation guide, Conservation agriculture, Atlas of farm animals in Arab countries, Parasite atlas, Atlas of perennial range plants; Journal 'Agriculture and Water in the Arab World'; annual technical reports
- **size:** Dozens of book-length PDFs (exact count unclear)
- **format:** PDF
- **license:** No licence statement found on publications page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - ACSAD headquartered in Damascus; includes Syria-specific disease mapping
- **quality notes:** Authoritative regional technical Arabic; veterinary content (camel, parasites, small ruminants) is rare in Arabic and valuable; ask ACSAD for reuse permission
- **ml use:** RAG knowledge base for livestock/veterinary and dryland crops; reviewer reference; QA generation with permission
- **source page:** https://acsad.org/?p=3180
- **found in batch:** 4 Arabic text corpora

### Syrian Ministry of Agriculture (MOAAR) technical crop guides (الأدلة الفنية)

- **url:** https://www.moaar.gov.sy/
- **publisher:** Ministry of Agriculture and Agrarian Reform, Syrian Arab Republic
- **contents:** Arabic technical guides hosted on moaar.gov.sy, titles seen in search index: technical guide to yellow maize cultivation, molokhia, protected houses (greenhouses), cherry trees, mulberry trees, oyster mushroom, guide to conversion to modern irrigation (دليل التحول للري الحديث), guide to wheat varieties in Syria
- **size:** At least 9 guide PDFs identified; full count unclear
- **format:** PDF
- **license:** Government publication; no licence found
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - official Syrian recommendations (varieties, dates, rates)
- **quality notes:** moaar.gov.sy was not reachable from this environment (network policy), so PDFs were not opened; titles and URLs come from web search index only
- **ml use:** Highest-priority RAG source for Syria-specific recommendations; ground truth for reviewer checks
- **source page:** https://www.moaar.gov.sy/moaar/storage/app/public/attachments/articles/الدليل-الفني-لزراعة-الذرة-الصفراء-3eRQbT.pdf
- **found in batch:** 4 Arabic text corpora

### ICARDA 'Conservation agriculture: opportunities for intensified farming and environmental conservation in dry areas' (Arabic edition)

- **url:** https://repo.mel.cgiar.org/items/f007f2ec-4d80-4238-93b8-501d9c505f5f/full
- **publisher:** ICARDA with ISPC; funded by ACIAR
- **contents:** Arabic synthesis of ICARDA conservation-agriculture (zero-till) work in dry areas, drawing mainly on the 2008-2011 ACIAR project in northern Iraq drylands; applicable to Syrian rainfed wheat/barley zones
- **size:** 1 report (pages not stated)
- **format:** PDF
- **license:** CC-BY-NC-4.0
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** high - zero-till for rainfed cereals was promoted in Syria/Iraq
- **quality notes:** Research-synthesis register, not farmer register
- **ml use:** RAG for conservation-agriculture questions; non-commercial pretraining
- **source page:** https://icarda.org/node/15516
- **found in batch:** 4 Arabic text corpora

### CGIAR Genebank crop regeneration guidelines - Arabic editions (lentil, chickpea, faba bean, small grains)

- **url:** https://genebanks.cgiar.org/resources/publications/lentil-ara
- **publisher:** CGIAR Genebank Platform / System-wide Genetic Resources Programme; Arabic versions by ICARDA Aleppo
- **contents:** Arabic crop-specific regeneration/seed multiplication guides covering growing conditions, isolation, pests and diseases (e.g. lentil: aphids, weevils, cutworms, rust, Fusarium wilt); files Lentil ARA, Chickpea ARA, Faba bean ARA, Small grains ARA
- **size:** 4+ short guides
- **format:** PDF
- **license:** Not stated on page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - legumes and cereals central to Syrian farming
- **quality notes:** Text extraction from some PDFs is garbled (Arabic font encoding) - may need OCR
- **ml use:** Seed production and crop-husbandry RAG; terminology
- **source page:** https://cropgenebank.sgrp.cgiar.org:443/images/file/other_crops/Faba_bean_ARA.pdf
- **found in batch:** 4 Arabic text corpora

### FAO Near East Regional IPM Programme - Farmer Field School supervisors' guide (Arabic, 2 parts)

- **url:** https://fscluster.org/sites/default/files/documents/ffs_ar_01.pdf
- **publisher:** FAO Regional IPM Programme for the Near East (GTFS/REM/070/ITA, Italian trust fund); hosted by Global Food Security Cluster
- **contents:** Arabic guide for IPM Farmer Field School supervisors: IPM principles, adult learning, agro-ecosystem analysis, field sampling, economic thresholds, curriculum design, evaluation; examples from Syria, Jordan, Lebanon, Egypt, Palestine, Iran (part 1 ~75-80 p.; part 2 ffs_ar_02.pdf)
- **size:** 2 PDFs, ~80 pages each (part 2 size unclear)
- **format:** PDF (text)
- **license:** FAO copyright; non-commercial use permitted with acknowledgement, other re-use by request (FAO permissions page)
- **commercial reuse:** no
- **redistribution:** unclear
- **syria relevance:** very high - Syria was a core country of the programme (c. 2005)
- **quality notes:** Methodology-heavy; good source of Arabic IPM vocabulary and agro-ecosystem-analysis reasoning
- **ml use:** RAG for IPM reasoning; template for farmer-facing explanation style; reviewer background
- **source page:** https://fscluster.org/sites/default/files/documents/ffs_ar_02.pdf
- **found in batch:** 4 Arabic text corpora

### FAO Arabic-language extension guides (e.g. Tomato value chain & loss reduction extension guide, Egypt 2022; red palm weevil FFS guide 2023; livestock FFS guidelines 2018)

- **url:** https://www.fao.org/3/ca5355ar/ca5355ar.pdf
- **publisher:** Food and Agriculture Organization of the United Nations (FAO)
- **contents:** Arabic extension guides: tomato GAP (varieties, soil prep, irrigation, fertilisation, pests/diseases, harvest/post-harvest, marketing; ~70 p.); FFS guide for red palm weevil management in NENA; FFS for small-scale livestock producers guidelines; sesame GAP facilitator guide (Sudan); rural advisory service assessments for Egypt, Lebanon, Jordan
- **size:** Dozens of Arabic titles across FAO repository (AFRAS lists 11 on one page); total Arabic count unclear
- **format:** PDF
- **license:** FAO copyright: free for private study, research, teaching and non-commercial products with acknowledgement; commercial re-use/adaptation requires FAO licence request
- **commercial reuse:** no
- **redistribution:** unclear
- **syria relevance:** medium-high - regional crops (tomato, date palm, livestock) and neighbouring-country contexts
- **quality notes:** High-quality, reviewed Arabic; must request licence for commercial model training or redistribution
- **ml use:** RAG; QA generation (non-commercial or with licence); terminology
- **source page:** https://fao.org/publications/about-fao-publishing/permissions/en
- **found in batch:** 4 Arabic text corpora

### Jordan NARC technical production guides and extension bulletins (الأدلة الفنية والنشرات الإرشادية)

- **url:** https://www.narc.gov.jo/ebv4.0/root_storage/ar/eb_list_page/grape.pdf
- **publisher:** National Agricultural Research Center (NARC), Jordan; some with Ministry of Agriculture, FAO and IFAD-funded REGEP project
- **contents:** Arabic technical guides and bulletins, e.g. 'Technical guideline for grape production in Jordan' (2nd ed., ~190 p.: local varieties Salti/Zayni/Darawishi/Halwani, training & pruning, fertigation, diseases, pests, pesticide active ingredients, harvest, Jordanian table-grape standard); also guava, sweet & hot pepper, post-harvest practices, climate-smart agriculture, garden research bulletins; Jordan Open Data lists 'Agricultural flyers' dataset (13 resources, Arabic/English) from NARC
- **size:** Dozens of PDFs (13 resources in open-data listing; more on NARC e-library)
- **format:** PDF
- **license:** Not specified (open data listing has no licence)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - Jordan shares Syrian agro-climate, varieties and pests (Levant)
- **quality notes:** Recent, detailed, farmer/extension register with concrete active ingredients and rates; closest analogue to Syrian guides that is reachable
- **ml use:** High-value RAG and QA-generation source for Levantine horticulture; reviewer reference
- **source page:** https://www.opendata.gov.jo/en/dataset/metadata/agricultural-flyers-620-2024
- **found in batch:** 4 Arabic text corpora

### Saudi Ministry of Environment, Water & Agriculture (MEWA) - Agricultural Diary (المفكرة الزراعية) and extension booklets

- **url:** https://mewa.gov.sa/ar/InformationCenter/AwarenessCenter/AgricultureCalendar/Documents/agire1.pdf
- **publisher:** Ministry of Environment, Water and Agriculture, Saudi Arabia (Directorate General of Agricultural Extension)
- **contents:** Agricultural Diary 6th ed. (1432 AH/2011, ~50 p.): extension system, cooperatives, Agricultural Development Fund loans, modern irrigation & water-use efficiency, organic farming, and glossaries of local names for vegetables, fruits, field crops, operations, animal diseases, crop pests, plant diseases and beekeeping terms; MEWA also hosts greenhouse production/protection booklets
- **size:** At least 2 booklets identified
- **format:** PDF
- **license:** Government publication; no licence found
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low-medium - Gulf conditions, but glossaries of colloquial names for pests/diseases are useful
- **quality notes:** Older edition; glossary sections valuable for dialect term mapping
- **ml use:** Terminology/synonym lists (local names -> standard terms); RAG for irrigation efficiency
- **source page:** https://mewa.gov.sa/ar/Ministry/Agencies/AgencyofAgriculture/Topics/SiteAssets/Pages/GreensProdanProtiction/Book%20mofakra%20%282%29.pdf
- **found in batch:** 4 Arabic text corpora

### Access Agriculture - Arabic-language farmer training video platform

- **url:** https://www.accessagriculture.org/ar
- **publisher:** Access Agriculture (Belgium/Kenya-based NGO); funders incl. European Commission, GIZ, SDC, FAO, Enabel, Misereor, Mastercard Foundation
- **contents:** Farmer-to-farmer training videos with Arabic audio/subtitles: livestock (goats, sheep, cattle), plant health & pest control, sustainable land management, agroecology, cereals/legumes/oilseeds, vegetables & fruit, aquaculture, post-harvest, business skills; launch article says nearly 200 Arabic videos; Arabic landing page showed ~65 unique titles
- **size:** ~65-200 Arabic videos
- **format:** MP4 video (+ factsheets planned)
- **license:** 'All rights reserved' footer on Arabic page; reuse terms not stated (English videos mirrored on HF by a third party under CC BY-NC-SA)
- **commercial reuse:** no
- **redistribution:** unclear
- **syria relevance:** medium - generic smallholder practices, some relevant to Syrian livestock/vegetable farmers; no Syria mention
- **quality notes:** High-quality pedagogy; MSA/dialect mix; would need ASR transcription; seek permission
- **ml use:** ASR -> Arabic transcripts for RAG and farmer-register language; video-grounded QA design
- **source page:** https://accessagriculture.org/news/exciting-milestone-launch-access-agriculture-arabic-language-platform
- **found in batch:** 4 Arabic text corpora

### Wikifarmer - Arabic library (مكتبة ويكيفارمر)

- **url:** https://wikifarmer.com/library/ar
- **publisher:** Wikifarmer (Greece-based agricultural knowledge platform)
- **contents:** Arabic articles and guides (library spans thousands of articles in 17 languages): crops, livestock, sustainability, agricultural principles, food science, smart farming, horticulture, glossaries, seed collection
- **size:** Arabic count unclear (thousands across 17 languages)
- **format:** HTML
- **license:** 'Copyright 2017-2027 Wikifarmer. All rights reserved'; separate library terms of use
- **commercial reuse:** no
- **redistribution:** no
- **syria relevance:** medium - generic crop guides (olive, wheat, tomato etc.) translated to Arabic
- **quality notes:** Translated from English, generic; not Syria-specific; rights reserved
- **ml use:** Retrieval only with permission; benchmark for generic coverage
- **source page:** https://wikifarmer.com/ar/
- **found in batch:** 4 Arabic text corpora

### ICARDA legacy Arabic proceedings and manuals on MEL under CC BY-SA 4.0 (e.g. 'Seed production in the Arabian Peninsula', 1989)

- **url:** https://repo.mel.cgiar.org/items/3fc5e4f0-46a0-44aa-b091-7af9b4388158/full
- **publisher:** International Center for Agricultural Research in the Dry Areas (ICARDA)
- **contents:** Older Arabic ICARDA outputs digitised on MEL with dc.rights CC-BY-SA-4.0, e.g. proceedings of the seminar on seed production in the Arabian Peninsula (Sana'a 1988) with selected course papers; same licence seen on Arabic faba bean pest guide (1986) and broomrape guide (1996)
- **size:** Many items (exact count of CC BY-SA Arabic items unclear)
- **format:** PDF (often scanned - OCR needed)
- **license:** CC-BY-SA-4.0 (per item dc.rights)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - produced at ICARDA Aleppo; dryland crops
- **quality notes:** Older content; scanned typescript likely; licence differs from newer ICARDA items (CC BY-NC) - filter MEL by dc.rights
- **ml use:** Commercially reusable Arabic pretraining/RAG material after OCR; note share-alike
- **source page:** https://repo.mel.cgiar.org/items/a7db79bb-3205-4f1f-a530-a2a9043b4f0e/full
- **found in batch:** 4 Arabic text corpora

### FAO Family Farming Knowledge Platform - Arabic resources (incl. Arabic farmer videos, e.g. 'Natural farming: seed production' by Terre et Humanisme)

- **url:** https://www.fao.org/family-farming/detail/en/c/1332898/
- **publisher:** FAO (aggregator); items by many organisations
- **contents:** Database of family-farming resources with Arabic items (videos, guides, policy docs); example: Arabic YouTube video on seed production (Terre et Humanisme, Morocco, 2016); Arabic item on Syria rangeland (Management of rangeland and steppe development in Syria, via Rangelands Gateway)
- **size:** Arabic item count unclear
- **format:** Links to PDFs/videos
- **license:** Per item; mostly not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium
- **quality notes:** Aggregator; use as discovery index
- **ml use:** Discovery of Arabic extension materials for further licensing
- **source page:** https://www.fao.org/family-farming/detail/ar/c/1750438/
- **found in batch:** 4 Arabic text corpora

### Egypt Ministry of Agriculture / ARC Central Administration for Agricultural Extension - extension bulletins (نشرات إرشادية)

- **url:** https://iraqi-datepalms.net/wp-content/uploads/2020/02/نخيل-البلح-نشر.pdf.pdf
- **publisher:** Central Administration for Agricultural Extension, Agricultural Research Center (ARC), Ministry of Agriculture and Land Reclamation, Egypt
- **contents:** Large series of Arabic crop and livestock extension bulletins issued with ARC research institutes, e.g. 'Date palm' bulletin (2020, 66+ pp.: varieties, propagation, salinity & irrigation, fertilisation, pollination, thinning, harvest, GAP, diseases, pests, nematodes); since May 2025 bulletins offered via barcode service; TV programme 'Sir al-Ard' and radio serials planned for the same channel
- **size:** Hundreds of bulletins historically (exact count unclear); one bulletin often 20-70 pages
- **format:** PDF (scattered copies; no central open repository found)
- **license:** Government publication; no licence found
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Egyptian irrigated conditions, but crop husbandry, pest and livestock content transfer well
- **quality notes:** Very large, well-edited Arabic corpus in farmer register; dispersed across third-party mirrors - provenance must be checked; seek agreement with ARC for bulk access
- **ml use:** RAG and QA generation (with permission); farmer-register style; Arabic pest/disease names
- **source page:** https://www.maspero.eg/economy/2025/05/29/866478/الزراعة-تطلق-خدمة-الحصول-على-نشراتها-الإرشادية-باستخدام-الباركود
- **found in batch:** 4 Arabic text corpora

### ICARDA Farmer's Guide: Farming with wild pollinators (دليل الفلاح - الزراعة بالملقحات البرية), Morocco 2019

- **url:** https://mel.cgiar.org/reporting/download/hash/778229ef0a4434610a0a0c28b34cd887
- **publisher:** ICARDA with Moroccan partners (Farming with Alternative Pollinators project)
- **contents:** ~26-page illustrated Arabic farmer guide: why wild pollinators matter, avoiding spraying during pollinator activity, reduced tillage, flowering strips, nesting sites and water, crop-specific tips for faba bean, eggplant, zucchini, apple; companion MEL item on faba bean pollinators in Arabic
- **size:** 1 guide, ~26 pages
- **format:** PDF
- **license:** Creative Commons Attribution 3.0 (stated in document)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium-high - crops and pollinator issues shared with Syria
- **quality notes:** Farmer register; good model of simple Arabic advisory text; commercially reusable
- **ml use:** SFT/RAG seed in farmer register; style template for answers; pesticide-timing safety advice
- **source page:** https://dspacetest.mel.cgiar.org/items/833b4295-ca9f-4351-aa18-1419a52a2102/full
- **found in batch:** 4 Arabic text corpora

### Agricultural Agenda (crop calendar guidance) for the 15 Major Crops in NW Syria [EN-AR] - Food Security Cluster ATWG

- **url:** https://demo-fsc.nuvole.org/gaziantep/document/agricultural-agenda-15-major-crops-nw
- **publisher:** Food Security & Livelihoods Cluster/Sector, Syria Cross-border hub (Gaziantep), Agricultural Technical Working Group (NGOs, FAO)
- **contents:** Bilingual English-Arabic manual giving crop calendars (optimal planting, harvest, shipping and marketing dates and growth stages) for 15 major crops of Northwest Syria, addressing climate change, fuel scarcity and resource allocation; ATWG strategic plan 2024-2025 (English) describes NWS challenges
- **size:** 1 PDF, 2.29 MB (posted Jul 2023; relisted 7 Feb 2024)
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - NW Syria (Idlib, north Aleppo) field calendar
- **quality notes:** Attachment link not exposed to this environment; download via fscluster.org Gaziantep documents page
- **ml use:** Ground truth for timing questions (when to sow/harvest) in NW Syria; reviewer reference; structured calendar table for tool use
- **source page:** https://fscluster.org/gaziantep/documents
- **found in batch:** 4 Arabic text corpora

### Palestinian Agricultural Development Association (PARC) Arabic bulletins ('Al-Ard wa al-Nas')

- **url:** https://pal-arc.org/uploads/17636324441716713694.pdf
- **publisher:** Palestinian Agricultural Development Association (PARC)
- **contents:** Quarterly Arabic bulletin (e.g. Issue 2, Oct 2025, ~17 p.): olive harvest, Gaza agricultural recovery, treated-water irrigation in Jenin, Medjool date profile, community projects; PARC site hosts further Arabic PDFs
- **size:** Multiple issues; ~17 pages each
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low-medium - Levantine olive/irrigation topics; news register rather than technical
- **quality notes:** Mostly NGO news; limited technical depth
- **ml use:** Levantine agricultural vocabulary; minor RAG
- **source page:** https://pal-arc.org/uploads/17587945891733434611.pdf
- **found in batch:** 4 Arabic text corpora

### ACSAD journal 'Agriculture and Water in the Arab World' (مجلة الزراعة والمياه في الوطن العربي)

- **url:** https://www.acsad.org/images/pdf/jawaw/issues/issue30-2016.pdf
- **publisher:** Arab Center for the Studies of Arid Zones and Dry Lands (ACSAD), Damascus
- **contents:** Popular-science Arabic magazine: e.g. issue 30 (2016, 41+ pp.) on Arab cereal production, conservation agriculture & climate, saline-water irrigation, rangeland condition, dryland afforestation survival, Haloxylon for dune fixation, organic fertiliser and composting in Syria, automated feeding for young ruminants, irrigation water conservation
- **size:** 30+ issues (to 2016 at least)
- **format:** PDF (whole issues)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - Damascus-based, Syria case studies
- **quality notes:** Accessible semi-technical Arabic - close to extension register; good for explanatory answer style
- **ml use:** RAG + QA generation (with permission); style reference
- **source page:** https://acsad.org/?p=3180
- **found in batch:** 4 Arabic text corpora

## fire (8)

### NASA FIRMS active fires (MODIS; VIIRS S-NPP/NOAA-20 separately) - GEE 'FIRMS'

- **url:** https://developers.google.com/earth-engine/datasets/catalog/FIRMS
- **publisher:** NASA LANCE / EOSDIS
- **contents:** Daily rasterised MODIS MCD14DL active-fire detections (1 km) with brightness temperature T21, confidence and line number; Nov 2000-present. VIIRS 375 m fire datasets are listed separately.
- **size:** Global daily
- **format:** GEE ImageCollection; CSV/SHP/KML from FIRMS website
- **license:** NASA Data and Information Policy (full and open); follow LANCE citation/disclaimer when redistributing
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - tracks forest fires in Latakia/Tartus/Hama (2020, July 2025) and the widespread crop-field burning in NE/NW Syria
- **quality notes:** NRT data 'not considered science quality'; points are 1 km pixel centroids; confidence meaning varies regionally. PAX used VIIRS FIRMS 2012-2021 for Syria. [commercial_reuse: yes (open NASA policy)] [redistribution: yes (with LANCE citation/disclaimer)]
- **ml use:** Attribute tree-loss pixels to fire vs cutting; build a Syria crop-fire calendar; alert feature in the assistant ('fires reported near your village this week').
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/FIRMS ; https://paxforpeace.nl/media/download/PAX_axed_and_burned.pdf
- **found in batch:** 2 HDX and remote sensing

### MODIS MCD64A1 v6.1 monthly burned area 500 m

- **url:** https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MCD64A1
- **publisher:** NASA LP DAAC / USGS EROS
- **contents:** Monthly burned-area product, 500 m: BurnDate (day of year), Uncertainty, QA, FirstDay/LastDay; Nov 2000-present.
- **size:** Global monthly
- **format:** GEE ImageCollection; HDF
- **license:** LP DAAC MODIS data: no restrictions on use, sale or redistribution
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - 20+ year record of large burns (forest and stubble/crop fires) in Syria
- **quality notes:** 500 m misses small fires and narrow forest strips.
- **ml use:** Long-term fire-history feature; coarse labels for training Sentinel-2 burned-area models.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MCD64A1
- **found in batch:** 2 HDX and remote sensing

### CLMS Global Burnt Area v4 daily 300 m (Sentinel-3, 2025-present)

- **url:** https://land.copernicus.eu/en/products/vegetation/burnt-area-v4-daily-300m
- **publisher:** Copernicus Land Monitoring Service (EU)
- **contents:** Daily global burn-scar maps from Sentinel-3 OLCI+SLSTR at 300 m with burn date and burnt fraction per pixel; Jan 2025-present (earlier v3/v3.1 series cover 2019-).
- **size:** Global daily rasters
- **format:** Gridded raster via Copernicus Browser, OData, S3 (/eodata/CLMS/bio-geophysical/burnt_area/ba_global_300m_daily_v4)
- **license:** CLMS data policy (licence not stated on page; DOI 10.2909/bfd77180-7d7c-4c1c-b193-1489f735d5f1)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - covers the July 2025 Latakia wildfires
- **quality notes:** 300 m; use Sentinel-2 dNBR for field/forest-patch detail.
- **ml use:** Quick burn-extent layer for the 2025 fire season; training/validation of S2 burn models.
- **source page:** https://land.copernicus.eu/en/products/vegetation/burnt-area-v4-daily-300m
- **found in batch:** 2 HDX and remote sensing

### Copernicus EMS Rapid Mapping EMSR811 - Wildfire in Latakia, Syria (July 2025)

- **url:** https://mapping.emergency.copernicus.eu/news/wildfire-in-latakia-syria/
- **publisher:** Copernicus Emergency Management Service (EU)
- **contents:** Activation EMSR811 for the wildfire reported 3 July 2025 in the Latakia coastal mountains; products requested: reference mapping, first estimate, wildfire extent and damage assessment; linked situational-reporting StoryMap. (International Charter activation 971 also covered the fire.)
- **size:** unclear (map products)
- **format:** PDF maps and vector delineations (typical EMS formats; not confirmed on page)
- **license:** EMS terms and conditions (not read); page footer (c) European Union
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - official burn extent for the largest recent Syrian forest fire
- **quality notes:** Burned-area figures not on the news page.
- **ml use:** Reference burn polygons to validate Sentinel-2 dNBR burned-forest maps and to train fire-loss vs cutting classification.
- **source page:** https://mapping.emergency.copernicus.eu/news/wildfire-in-latakia-syria/
- **found in batch:** 2 HDX and remote sensing

### Burned area determination using Sentinel-2 in Syria's 2020 forest fires (Al-hasn & Almuhammad, J. For. Sci. 2022)

- **url:** https://www.agriculturejournals.cz/artkey/jfs-202203-0002_burned-area-determination-using-sentinel-2-satellite-images-and-the-impact-of-fire-on-the-availability-of-soil.php
- **publisher:** GCSAR Damascus authors; Journal of Forest Science 68(3):96-106
- **contents:** Sentinel-2 NBR, dNBR, BAIS2 and NDVI mapping of Pinus brutia forest burned 2 Sep-15 Oct 2020 at Al-Fazeen, Sawda and Gard Al-rihan, plus soil nutrient sampling (0-30 cm).
- **size:** Article
- **format:** PDF article
- **license:** CC BY-NC 4.0 (article)
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** high - Syrian authors, Syrian forest sites, Sentinel-2 method
- **quality notes:** No dataset released; thresholds and area figures not on landing page. [commercial_reuse: no (NC licence)] [redistribution: yes (non-commercial, attribution)]
- **ml use:** Method template (dNBR thresholds) for the burn-mapping step; Syrian soil-after-fire facts for the assistant.
- **source page:** https://www.agriculturejournals.cz/artkey/jfs-202203-0002_burned-area-determination-using-sentinel-2-satellite-images-and-the-impact-of-fire-on-the-availability-of-soil.php
- **found in batch:** 2 HDX and remote sensing

### Burned wheat fields in Al-Hassakeh 2019-2020 (Regional Environmental Change, doi 10.1007/s10113-022-01976-2)

- **url:** https://link.springer.com/article/10.1007/s10113-022-01976-2
- **publisher:** Springer - Regional Environmental Change (authors not captured)
- **contents:** MODIS MCD64A1/MCD12Q1/MCD43A4, Landsat 8 and Sentinel-2 dNBR mapping of May-June pre-harvest cropland burning 2001-2020 in Al-Hassakeh; March NDVI wheat mask; VIIRS validation. ~8% of farmland burned in May-June 2019 (~12x the 2001-2020 average); MODIS missed 45% of small burned fields vs Sentinel-2; Landsat 8 missed 28%.
- **size:** Article
- **format:** Article
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Syria's breadbasket, conflict-related crop burning
- **quality notes:** Data availability not stated in text read.
- **ml use:** Shows Sentinel-2 is needed for small-field burn detection; method and statistics for an 'is my area at fire risk before harvest' advisory.
- **source page:** https://link.springer.com/article/10.1007/s10113-022-01976-2
- **found in batch:** 2 HDX and remote sensing

### NASA VIIRS I-Band 375 m Active Fire product (Suomi NPP, NOAA-20, NOAA-21) via FIRMS/LANCE

- **url:** https://earthdata.nasa.gov/data/instruments/viirs/viirs-i-band-375-m-active-fire-data
- **publisher:** NASA LANCE / FIRMS
- **contents:** 375 m active-fire detections with lat/lon, brightness temperatures (ti4, ti5), scan/track, date/time, day/night, fire radiative power (MW), confidence (low/nominal/high); global coverage ~every 12 h from three satellites (3-4 looks/day at mid-latitudes); Suomi NPP since late 2011.
- **size:** Global daily point files
- **format:** CSV/SHP/KML via FIRMS; GIS files via LANCE; GEE raster NASA/LANCE/SNPP_VIIRS/C2
- **license:** NASA open data policy (use policy not restated on page)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - better than MODIS for small Syrian crop-stubble fires and for mapping the 2020/2025 coastal forest fire perimeters
- **quality notes:** Suomi NPP end-of-life expected by Oct 2026; NRT version differs from science-quality archive. [commercial_reuse: yes (NASA open data, not restated on page)] [redistribution: yes (cite LANCE/FIRMS)]
- **ml use:** Fire occurrence features and fire/cutting attribution for tree-loss pixels; real-time fire alerts in the assistant; PAX used VIIRS FIRMS 2012-2021 for Syria.
- **source page:** https://earthdata.nasa.gov/data/instruments/viirs/viirs-i-band-375-m-active-fire-data
- **found in batch:** 2 HDX and remote sensing

### Search and Rescue Operations in Northwest Syria incl. agricultural fire response (White Helmets, HDX)

- **url:** https://response.reliefweb.int/whole-syria/data?page=2
- **publisher:** The White Helmets (Syria Civil Defence)
- **contents:** Operational data on search-and-rescue work incl. an agricultural-fire prevention plan with response points; companion ambulance and women/family health datasets.
- **size:** unclear ('Download + 7 more')
- **format:** unclear
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - ground records of crop/forest fire responses in NW Syria
- **quality notes:** Seen in ReliefWeb listing only (posted 10 Sep 2024).
- **ml use:** Ground-truth fire events to validate FIRMS/Sentinel-2 burned-field detections in Idlib/Aleppo.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=2
- **found in batch:** 2 HDX and remote sensing

## food_security (19)

### FAO GIEWS Country Brief: Syrian Arab Republic (current + PDF archive)

- **url:** https://www.fao.org/giews/countrybrief/country.jsp?code=SYR
- **publisher:** FAO GIEWS
- **contents:** Regularly updated brief (latest read: reference date 7 Dec 2026) on crop conditions (winter wheat/barley planting, rainfall outlook), wheat production estimates (~2.9 Mt in 2026), cereal import requirements, retail prices of rice/bread, IPC food insecurity; links to archive PDF of all past briefs, FPMA price tool and EO indicators.
- **size:** Single multi-page brief per update; archive PDF of past issues (page count not stated)
- **format:** HTML, PDF (Arabic-language version of page also exists)
- **license:** FAO terms (FAO statistical databases CC BY 4.0 unless stated; brief itself license not stated on page)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - authoritative national crop/food-security narrative for Syria, updated several times per year
- **quality notes:** Official FAO estimates; concise; archive allows building a time series of seasonal narratives back many years.
- **ml use:** RAG grounding for questions on current season, production, prices; source of dated facts for evaluation questions (e.g. 'what was 2026 wheat output'); archive can build temporal QA.
- **source page:** https://www.fao.org/giews/countrybrief/country.jsp?code=SYR
- **found in batch:** 1 core hubs

### FAO/WFP Crop and Food Security Assessment Mission (CFSAM) reports - Syrian Arab Republic

- **url:** https://syria.un.org/en/node/29040
- **publisher:** FAO & WFP
- **contents:** Joint missions estimating national crop production (wheat, barley etc.) and food security; e.g. 2019 mission with 3 weeks of field data in 10 of 14 governorates and meetings with the Ministry of Agriculture; 2018 CFSAM reported wheat at 1.2 Mt (29-year low). English and Arabic pages.
- **size:** Report per mission (page count not stated)
- **format:** PDF
- **license:** Not stated on pages read
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - the most detailed independent crop production assessments for Syria, with governorate-level field observations
- **quality notes:** Irregular frequency; most recent CFSAM on pages read is 2019 (2018 report at fao.org/3/CA1805EN). Later years covered by GIEWS/DIEM instead.
- **ml use:** High-value RAG documents on crop production constraints (inputs, irrigation, pests, rainfall) per governorate; evaluation facts.
- **source page:** https://syria.un.org/en/node/29040 ; https://www.fao.org/newsroom/detail/Erratic-weather-and-prolonged-conflict-take-toll-on-Syria-s-agricultural-output/en
- **found in batch:** 1 core hubs

### FAO DIEM-Impact reports: Syria post-earthquake agricultural livelihoods assessments (2023, 2024)

- **url:** https://openknowledge.fao.org/items/49fd7010-10c1-41ae-8a03-7f2da3758b8c
- **publisher:** FAO Data in Emergencies (DIEM)
- **contents:** Rapid needs assessment (Apr 2023; 190 interviews in 135 communities per related-item text) and impact assessment (Sep 2024; survey of 3,325 rural households in 17 sub-districts of Aleppo and Idleb) on earthquake effects on crops, livestock, inputs and food security in NW Syria.
- **size:** 2 reports
- **format:** PDF
- **license:** Not stated on pages read (FAO OKR)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - household-level agricultural livelihood evidence for NW Syria
- **quality notes:** Reports only; FAO microdata catalogue (DIEM) page read did not list Syria microdata; FAO DB terms say DIEM provides aggregated data only.
- **ml use:** RAG context on farmer constraints in Aleppo/Idleb; realistic scenario questions for evaluation.
- **source page:** https://openknowledge.fao.org/items/be521916-e117-4cd1-bd4d-b2ebabec2953 ; https://openknowledge.fao.org/items/49fd7010-10c1-41ae-8a03-7f2da3758b8c ; https://www.fao.org/contact-us/terms/db-terms-of-use
- **found in batch:** 1 core hubs

### Syrian Arab Republic - Monthly food price estimates by product and market (World Bank RTFP)

- **url:** https://datacatalog.worldbank.org/search/dataset/0060198
- **publisher:** World Bank Group
- **contents:** Machine-learning estimates of monthly food prices by product and market in Syria (companion inflation dataset), designed to capture local price trends.
- **size:** Markets/products count not stated
- **format:** Via World Bank Microdata Library (format not stated on page)
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - Syria market-level food prices 2011-2025
- **quality notes:** Modelled (ML-imputed) prices, not raw observations.
- **ml use:** Context for farm-gate/market price questions; time-series features; evaluation of price-related answers.
- **source page:** https://datacatalog.worldbank.org/search/dataset/0060198
- **found in batch:** 1 core hubs

### WFP Global Food Prices Database (Syria subset, on HDX)

- **url:** https://data.humdata.org/dataset/aa40b3a8-2bc4-4826-9d82-82189bc5f392
- **publisher:** WFP VAM
- **contents:** Market food prices (e.g. maize, rice, beans, fish, sugar) including Syria; listing on Whole of Syria response data page notes the database is no longer updated there.
- **size:** Not stated
- **format:** CSV (HDX) - not verified
- **license:** Not shown on page read
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Syria market prices, but listing says no longer updated
- **quality notes:** HDX could not be reached from this environment; details from response.reliefweb.int listing only. [Also described in batch 2 HDX and remote sensing: Listing posted 10 Sep 2024. Also a global 'Global Food Prices Database (WFP)' on HDX described as no longer updated (76 countries, ~1,500 markets).]
- **ml use:** Price context for advisory answers; time-series QA.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=14
- **found in batch:** 1 core hubs

### iMMAP Crop Monitoring and Food Security Situation reports - Northeast & Northwest Syria

- **url:** https://immap.org/publications-and-resources/crop-monitoring-and-food-security-situation-update-in-northeast-syria-october-2023
- **publisher:** iMMAP
- **contents:** Periodic crop monitoring and food security updates for NE Syria (e.g. Oct 2023, 2021 mid-season) and NW Syria (Nov 2023), with recommendations for policymakers and humanitarians.
- **size:** Report PDFs
- **format:** PDF (English)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - NE/NW Syria season-specific crop monitoring
- **quality notes:** Page did not describe methods; PDFs not read in detail.
- **ml use:** RAG documents for season-specific crop status; evaluation scenarios.
- **source page:** https://immap.org/publications-and-resources/crop-monitoring-and-food-security-situation-update-in-northeast-syria-october-2023
- **found in batch:** 1 core hubs

### REACH Mid-Season State of Wheat and Barley Production in Northeast Syria (June 2024)

- **url:** https://repository.impact-initiatives.org/document/impact/5d378fea/REACH-SYR_Mid-Season-Crop-Assessment.pdf
- **publisher:** REACH / Food Security and Livelihoods Working Group
- **contents:** In-person interviews with 1,220 wheat and barley farmers (>=10 donums) in 24 sub-districts of Aleppo, Al-Hasakeh, Deir-ez-Zor, Ar-Raqqa (24 Apr-5 May 2024): planting dates, germination, crop health (rainfall, diseases/fungi, weeds, soil fertility), yield expectations, irrigation (wheat mostly irrigated, barley mostly rainfed), input barriers (fertiliser, fuel, pesticides, seeds, machinery), coping, assistance needs.
- **size:** 1,220 respondents (factsheet)
- **format:** PDF factsheet
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - farmer-reported constraints for NE Syria winter cereals
- **quality notes:** Purposive sample, 'not representative of all farmers'; no public microdata mentioned.
- **ml use:** Source of realistic farmer problems to build Arabic evaluation prompts; RAG grounding.
- **source page:** https://repository.impact-initiatives.org/document/impact/5d378fea/REACH-SYR_Mid-Season-Crop-Assessment.pdf
- **found in batch:** 1 core hubs

### Wheat and Barley Post-Harvest Assessment 2023-2024 season - Northeast Syria (Jan 2025)

- **url:** https://reliefweb.int/report/syrian-arab-republic/wheat-and-barley-post-harvest-assessment-2023-2024-agricultural-season-situation-overview-january-2025-northeast-syria-nes
- **publisher:** Published via ReliefWeb (producing team not named on page)
- **contents:** Mixed methods: 986 farmer interviews across 32 sub-districts (22-30 Sep 2024), 46 key-informant interviews with agricultural authorities/experts, remote sensing and desk review; production trends, climate challenges, input constraints, coping, finances.
- **size:** 986 + 46 interviews
- **format:** Report (HTML/PDF)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - recent NE Syria post-harvest farmer evidence
- **quality notes:** Purposive quota sampling; findings indicative only; dataset availability not stated.
- **ml use:** RAG grounding; scenario-based evaluation items on post-harvest losses and coping.
- **source page:** https://reliefweb.int/report/syrian-arab-republic/wheat-and-barley-post-harvest-assessment-2023-2024-agricultural-season-situation-overview-january-2025-northeast-syria-nes
- **found in batch:** 1 core hubs

### REACH / Cash Working Group Syria Joint Market Monitoring Initiative (JMMI)

- **url:** https://reliefweb.int/report/syrian-arab-republic/syria-joint-market-monitoring-initiative-jmmi-13-20-october-2025
- **publisher:** REACH / Cash Working Group
- **contents:** Nationwide (NE, NW, central-south) market monitoring: SMEB food and cooking fuel components, bread availability/prices, black-market diesel and petrol prices, market accessibility; recurring factsheets (many months 2022-2026 in repository).
- **size:** Not stated
- **format:** PDF factsheets
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - fuel (diesel for irrigation pumps) and food prices affect farm economics
- **quality notes:** No agricultural input (fertilizer) prices mentioned in page read; dataset availability not stated.
- **ml use:** Context for cost questions (diesel for irrigation); time-series evaluation.
- **source page:** https://reliefweb.int/report/syrian-arab-republic/syria-joint-market-monitoring-initiative-jmmi-13-20-october-2025
- **found in batch:** 1 core hubs

### UNHCR Livelihoods Programme Monitoring Beneficiary Survey 2022 - Syria (microdata)

- **url:** https://microdata.unhcr.org/index.php/catalog/1096
- **publisher:** UNHCR
- **contents:** Household survey of livelihoods beneficiaries incl. crop module (e.g. main crops cultivated last season from 29 crops such as wheat, lentils, olives, tomatoes; seasons planted per year).
- **size:** 6,278 records in household file (per variable page)
- **format:** Microdata (DDI/XML, JSON, PDF documentation)
- **license:** Terms of use linked; license not stated on pages read
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Syrian household crop-choice data
- **quality notes:** High missingness on crop variables (~71% missing); access conditions unclear.
- **ml use:** Distribution of crops grown by households to prioritise assistant topics; evaluation sampling.
- **source page:** https://microdata.unhcr.org/index.php/catalog/1096/variable/hh_V39 ; https://microdata.worldbank.org/catalog/6560/variable/hh/hh_V42?name=Crop2
- **found in batch:** 1 core hubs

### JRC ASAP - Anomaly Hotspots of Agricultural Production (warnings, indicators, crop masks, crop calendars) incl. Syria

- **url:** https://agricultural-production-hotspots.ec.europa.eu/download.php
- **publisher:** European Commission Joint Research Centre (JRC)
- **contents:** 10-day crop and rangeland warnings at GAUL1/GAUL2 (CSV since May 2001); monthly national hotspot assessments (since Oct 2016); 10-day indicator statistics per GAUL1 (FPAR, rainfall, SPI-1/3, zWSI, soil moisture) and rasters; global crop/rangeland area-fraction masks (~0.0045 deg, v04); phenology rasters; crop calendars; yield forecasts; Syria special focus/alert reports (e.g., 2021 drought).
- **size:** CSV time series and global rasters (size unclear)
- **format:** CSV, GeoTIFF/IMG, Shapefile, WMS/WFS, PDF
- **license:** Reuse authorised with acknowledgement (Commission Decision of 12 Dec 2011); 'as is'
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - operational early-warning for Syrian crop and rangeland conditions with governorate-level statistics
- **quality notes:** Coarse (MODIS/Sentinel-3-scale) indicators; GAUL boundaries differ from OCHA P-codes. [commercial_reuse: yes (EC reuse policy)] [redistribution: yes (acknowledge source)]
- **ml use:** Time-series labels of 'crop stress' per governorate to test the assistant's drought answers; features for yield nowcasting; crop calendars feed the assistant's planting advice.
- **source page:** https://agricultural-production-hotspots.ec.europa.eu/download.php
- **found in batch:** 2 HDX and remote sensing

### FEWS NET Syria - Food Security Outlooks, Key Message Updates, seasonal calendar, IPC-compatible classifications (Data Explorer)

- **url:** https://fews.net/middle-east-and-europe/syria
- **publisher:** Famine Early Warning Systems Network (FEWS NET)
- **contents:** Syria FSO/FSOU and KMU reports (latest listed: KMU Nov 2026-May 2027, projecting Crisis IPC3 in NE/NW Syria, Latakia, parts of Quneitra/Daraa; Emergency IPC4 for some camp IDPs/returnees; Stressed IPC2 in Tartus and most of south); Syria seasonal calendar; Data Explorer with area classifications, population estimates, prices and MoAAR crop production data (Syria country book).
- **size:** Reports + tabular/spatial downloads
- **format:** PDF, shapefile/GeoJSON, CSV, API (free account)
- **license:** FEWS NET Data Attribution policy (not read); not official USG information
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - one of the few projected food-security classifications for Syria (no official IPC for Syria)
- **quality notes:** Data Explorer needs free registration (not done).
- **ml use:** Ground truth for food-security questions in the review site; seasonal calendar for crop-stage-aware advice.
- **source page:** https://fews.net/middle-east-and-europe/syria
- **found in batch:** 2 HDX and remote sensing

### REACH Humanitarian Situation Overview in Syria (HSOS) - monthly KI community datasets NES/NWS

- **url:** https://repository.impact-initiatives.org/document/impact/0ee094ff/REACH_SYR_HSOS_Situation-Overview_NES_June-2024.pdf
- **publisher:** REACH Initiative (IMPACT)
- **contents:** Community-level key-informant monitoring (e.g., June 2024 NES: 1,029 communities, 3,419 KIs across Aleppo, Raqqa, Hasakeh, Deir-ez-Zor) incl. livelihoods, agriculture challenges (high operational costs 83%, selling difficulties 47%), prices, water, electricity; full dataset in Excel and dashboards; monthly 2017-2025 (e.g., July 2025 analysis).
- **size:** Excel per round (size unclear)
- **format:** XLSX + PDF situation overviews
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - community-level agricultural livelihood constraints across NE/NW Syria
- **quality notes:** Indicative, not representative; excludes camps. Dataset URL not given in PDF (usually on REACH Resource Centre/HDX).
- **ml use:** Realistic farmer problem distributions to generate/evaluate assistant Q&A (costs of inputs, marketing problems, water shortage); time series features.
- **source page:** https://repository.impact-initiatives.org/document/impact/0ee094ff/REACH_SYR_HSOS_Situation-Overview_NES_June-2024.pdf
- **found in batch:** 2 HDX and remote sensing

### WFP Integrated Context Analysis (ICA) Syria - 2018, 2020 (HDX) and 2025 technical paper

- **url:** https://data.humdata.org/es/dataset/wfp_ica_syr_2018
- **publisher:** World Food Programme
- **contents:** Overlay of historical food-insecurity trends with natural shocks (drought, floods), nutrition and land degradation layers at sub-national level to prioritise resilience areas; HDX datasets for 2018 and 2020 ('Download + 8/9 more'); 2025 technical paper (42 pp., public).
- **size:** unclear
- **format:** Shapefiles/CSV/PDF (exact unclear)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - drought recurrence and land degradation layers for Syria
- **quality notes:** HDX pages seen in search results / ReliefWeb listing only; HDX not opened.
- **ml use:** Drought-exposure and land-degradation features by district; context for resilience advice.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=10 ; https://wfp.tind.io/record/131302
- **found in batch:** 2 HDX and remote sensing

### Insecurity Insight - Conflict-Related Incidents Affecting Food Systems (incl. Syria) and Syria attacks dataset

- **url:** https://response.reliefweb.int/syria/data
- **publisher:** Insecurity Insight (on HDX)
- **contents:** Agency- and open-source-reported conflict events with foreseeable impacts on food systems (farms, crops, markets, food aid), multi-country incl. Syria; companion Syria dataset on attacks on aid, food and water systems, health, camps; earlier 'Conflict, Hunger and Aid Security (FIVC)' datasets.
- **size:** unclear
- **format:** XLSX/CSV (HDX)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - records incidents such as crop burning and attacks on farmland
- **quality notes:** Open-source event coding; completeness varies.
- **ml use:** Explains sudden field/orchard loss seen in imagery (link to incident dates/locations); safety context for the assistant.
- **source page:** https://response.reliefweb.int/syria/data ; https://response.reliefweb.int/whole-syria/data?page=0
- **found in batch:** 2 HDX and remote sensing

### Harmonized Food Insecurity Dataset (HFID) - monthly sub-national IPC/FEWS/WFP FCS-rCSI (Scientific Data 2025)

- **url:** https://arxiv.org/html/2501.06076v2
- **publisher:** Authors of HFID (Scientific Data, May 2025); mirrored on BTAA Geoportal
- **contents:** 311,838 records, 80 countries, 2007-present monthly, GADM admin1/2; variables: IPC/CH phase, FEWS NET phase, WFP FCS and rCSI (literature and real-time), aid/displacement indicators.
- **size:** HFID_hv1.csv + GADM.zip
- **format:** CSV + shapefiles
- **license:** not specified for data on page read (article CC BY 4.0)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Syria inclusion not confirmed (country list not on page); WFP real-time FCS/rCSI exists for Syria
- **quality notes:** Hosted on figshare; not verified.
- **ml use:** Monthly food-insecurity targets for models combining rainfall/NDVI/prices.
- **source page:** https://arxiv.org/html/2501.06076v2 ; https://geo.btaa.org/catalog/f069706c-b7c8-47d8-a1d8-27b93c0832d2
- **found in batch:** 2 HDX and remote sensing

### WFP HungerMap LIVE (Syria food consumption / coping monitoring)

- **url:** https://www.wfp.org/news/wfp-releases-hungermap-live-modernized-intelligence-platform-turns-data-global-hunger-early
- **publisher:** World Food Programme
- **contents:** Platform (modernised 16 Apr 2026) covering 50+ countries with IPC, climate, market and agricultural layers; earlier Syria weekly snapshots (e.g., 29 May 2020: 29.4% insufficient food consumption; mVAM phone surveys, rolling, 2-4 day lag).
- **size:** unclear
- **format:** Web platform (hungermap.wfp.org); PDF snapshots
- **license:** WFP terms (not read)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - near-real-time food consumption signal for Syria
- **quality notes:** No API/download details on page.
- **ml use:** Current-situation context for assistant; evaluation of time-sensitive answers.
- **source page:** https://www.wfp.org/news/wfp-releases-hungermap-live-modernized-intelligence-platform-turns-data-global-hunger-early ; https://www.fsinplatform.org/sites/default/files/resources/files/Syrian_Arab%20Republic.pdf
- **found in batch:** 2 HDX and remote sensing

### Syrian Arab Republic: Operational Presence (3W) and Humanitarian Response Plan projects (HDX)

- **url:** https://response.reliefweb.int/whole-syria/data?page=5
- **publisher:** OCHA / humanitarian partners; HPC Tools
- **contents:** Who-does-What-Where by sector (incl. Food Security & Agriculture) at sub-district level; HRP project lists (proposed/ongoing/completed).
- **size:** unclear ('Download + 8/11 more')
- **format:** XLSX/CSV
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - shows which organisations run agriculture/livelihood support where (referral info for the assistant)
- **quality notes:** Seen in listing only.
- **ml use:** Referral/retrieval data: which NGOs distribute seeds/fodder in a farmer's sub-district.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=5 ; https://response.reliefweb.int/whole-syria/data?page=3
- **found in batch:** 2 HDX and remote sensing

### Food Security Sector (FSS) Whole of Syria monthly dashboards (4W-based response figures)

- **url:** https://fscluster.org/sites/default/files/2024-05/FSS%20Whole%20of%20Syria%20Dashboard%20Feb%202024.pdf
- **publisher:** Food Security Cluster / Whole of Syria FSS
- **contents:** Monthly dashboards 2021-2024: food assistance beneficiaries by modality and livelihoods support by activity (e.g., Jan-Dec 2024: agriculture inputs 16,527 HH; livestock asset restoration 7,177 HH; animal treatment/vaccination 6,986 HH; infrastructure rehabilitation 32,674 HH), partner counts, funding (HRP 2024 USD 1.4B required).
- **size:** PDF per month
- **format:** PDF dashboards (underlying 4W not linked)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - shows agricultural support activity across Syria hubs
- **quality notes:** Hub-level only; raw 4W/5W not public on page (contact info.wos@fscluster.org - not contacted).
- **ml use:** Context for which support types exist (seed, livestock, vaccination) so the assistant can point farmers to programmes; reviewer reference figures.
- **source page:** https://fscluster.org/sites/default/files/2024-05/FSS%20Whole%20of%20Syria%20Dashboard%20Feb%202024.pdf
- **found in batch:** 2 HDX and remote sensing

## genetic_resources (4)

### Genesys PGR - accessions originating from Syria

- **url:** https://www.genesys-pgr.org/iso3166/SYR
- **publisher:** Crop Trust (Genesys) with data providers (ICARDA LBN002 etc.)
- **contents:** 32,488 accessions of Syrian origin: Triticum 7,030, Cicer 6,519, Hordeum 3,310, Vicia 3,082, Medicago 2,831; top species chickpea, bread wheat, barley, lentil, durum; held mainly by ICARDA (LBN002, 9,694), Australia, CIMMYT; 24,207 in ITPGRFA MLS; 17,287 available for distribution.
- **size:** 32,488 passport records
- **format:** Web, Genesys API, downloads
- **license:** Genesys terms of use (not stated on page); individual trait datasets carry own licenses
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Syrian landraces and wild relatives
- **quality notes:** Passport data mainly; trait data sparse per accession.
- **ml use:** Knowledge on Syrian landraces for variety/heritage questions; entity lists for NER.
- **source page:** https://www.genesys-pgr.org/iso3166/SYR ; https://www.genesys-pgr.org/wiews/SYR002
- **found in batch:** 1 core hubs

### ICARDA trait datasets on Genesys (e.g. CE9219 Wild wheat from Syria, 1991-92)

- **url:** https://www.genesys-pgr.org/datasets/5109325d-95ce-4240-a157-a1e03b9fc244
- **publisher:** ICARDA via Genesys
- **contents:** Evaluation data for 26 Syrian wild wheat accessions: waxiness, days to heading/maturity, awn length, cold tolerance, grain filling period, growth class, peduncle extrusion/length, spike length. Similar ICARDA datasets exist (e.g. CE9543 Yellow rust, CE0803 drought study at Tel Hadya).
- **size:** 26 accessions, 10 traits
- **format:** XLSX, ZIP, MCPD passport XLSX
- **license:** CC BY-NC-ND 4.0
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** medium - Syrian germplasm trait data
- **quality notes:** Small, old trials; ND prohibits derivatives.
- **ml use:** Limited: factual grounding on trait variation; not for model training derivatives due to ND.
- **source page:** https://www.genesys-pgr.org/datasets/5109325d-95ce-4240-a157-a1e03b9fc244
- **found in batch:** 1 core hubs

### Genesys – germplasm accessions of Syrian origin

- **url:** https://www.genesys-pgr.org/geo/SYR
- **publisher:** Genesys (Crop Trust) aggregating ICARDA (LBN002), AGG Australia, CIMMYT, USDA, etc.
- **contents:** 32,488 accessions originating from Syria: Triticum 7,030; Cicer 6,519; Hordeum 3,310; Vicia 3,082; Medicago 2,831; top holder LBN002 (ICARDA Terbol, 9,694); 24,207 in ITPGRFA MLS; 17,287 available for distribution.
- **size:** 32,488 passport records
- **format:** Web + downloadable passport data (Genesys)
- **license:** Genesys terms; material under SMTA
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – Syrian landraces repatriation and variety advice.
- **quality notes:** Passport data quality varies.
- **ml use:** Variety/landrace knowledge; linking varieties to regions.
- **source page:** https://www.genesys-pgr.org/geo/JOR
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Genesys – Jordan NARC genebank (JOR105) and Jordan-origin accessions

- **url:** https://www.genesys-pgr.org/geo/JOR
- **publisher:** Genesys; NARC Jordan
- **contents:** 14,200 Jordan-origin accessions (Triticum 3,088; Hordeum 2,619; Medicago 1,525; Lens culinaris 682; wild T. dicoccoides 563); NARC (JOR105) contributes 4,916 accessions.
- **size:** 14,200 records
- **format:** Web/passport download
- **license:** Genesys terms
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – shared Hauran/Levant landraces and wild relatives.
- **quality notes:** —
- **ml use:** Germplasm knowledge base.
- **source page:** https://www.genesys-pgr.org/geo/JOR
- **found in batch:** 3 Lebanon Jordan Turkey and regional

## journal_corpus (11)

### Damascus University Journal of Agricultural Sciences (مجلة جامعة دمشق للعلوم الزراعية)

- **url:** https://journal.damascusuniversity.edu.sy/index.php/agrj/en/issue/current
- **publisher:** Damascus University, Syria
- **contents:** Peer-reviewed Syrian agricultural research articles (field crops, horticulture incl. olive, plant protection, soil, animal production, agricultural economics); current issue Vol. 42 No. 2 (2026) has 19 articles, 17 with Arabic PDFs; titles/abstracts in Arabic and English
- **size:** 42 volumes (1985-2026); ~19 articles per issue in current issue; full archive count unclear
- **format:** PDF (Arabic) via OJS; metadata via OJS/DOAJ
- **license:** CC BY-NC-SA (per DOAJ record); open access since 2018
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** very high - Syrian trials, Syrian varieties, Syrian agro-ecological zones
- **quality notes:** Peer-reviewed academic Arabic; technical register not farmer register; PDFs need OCR/text extraction and table handling
- **ml use:** RAG corpus for Syria-specific agronomy facts; domain-adaptive pretraining on technical Arabic (non-commercial licence constraint); source of Arabic terminology
- **source page:** https://doaj.org/toc/2789-7214
- **found in batch:** 4 Arabic text corpora

### Latakia (formerly Tishreen) University Journal - Biological Sciences Series (مجلة جامعة اللاذقية - سلسلة العلوم البيولوجية)

- **url:** https://journal.latakia-univ.edu.sy/index.php/bioscnc/ar/issue/archive
- **publisher:** Latakia University (formerly Tishreen University), Syria
- **contents:** Arabic research articles (English abstracts) in agriculture, plant protection, animal production, agricultural economics and biology from the Syrian coast region; e.g. article on Syrian agricultural exports in Vol. 39 No. 2 (2017)
- **size:** Multi-decade archive (Vol. 39 = 2017); total article count unclear
- **format:** PDF via OJS
- **license:** CC BY-NC-SA 4.0 (stated on article page)
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** very high - coastal Syria (citrus, olive, tobacco, greenhouse vegetables)
- **quality notes:** Old URLs at journal.tishreen.edu.sy redirect to journal.latakia-univ.edu.sy; PDF language labels in OJS metadata are unreliable
- **ml use:** RAG and non-commercial domain pretraining on Syrian coastal agriculture; terminology
- **source page:** https://journal.latakia-univ.edu.sy/index.php/bioscnc/ar/article/view/3445
- **found in batch:** 4 Arabic text corpora

### Iraqi Journal of Agricultural Sciences (مجلة العلوم الزراعية العراقية)

- **url:** https://www.jcoagri.uobaghdad.edu.iq/index.php/intro/about
- **publisher:** College of Agricultural Engineering Sciences, University of Baghdad
- **contents:** Peer-reviewed research since 1966 across 19 areas incl. field crops, horticulture, plant pathology, entomology, soil, irrigation, animal husbandry, poultry, veterinary sciences, food science, extension; Arabic and English articles; also hosted on Iraqi Academic Scientific Journals platform (IASJ)
- **size:** Bimonthly (6 issues/volume), monthly in 2026; volumes 1966-2026; article count unclear
- **format:** PDF via OJS and IASJ
- **license:** CC BY 4.0 (stated on journal About page and IASJ page)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - Mesopotamian/Jazira conditions overlap NE Syria (wheat, barley, date palm, sheep, salinity)
- **quality notes:** One of few Arabic-region agri journals with a commercially reusable licence; mixed Arabic/English, needs language filter
- **ml use:** Commercially usable pretraining/RAG corpus; QA generation from abstracts
- **source page:** https://iasj.rdd.edu.iq/journals/journal/view/59
- **found in batch:** 4 Arabic text corpora

### Iraqi Academic Scientific Journals platform (IASJ) - agricultural and veterinary journals

- **url:** https://iasj.rdd.edu.iq/journals/journal/view/59
- **publisher:** Ministry of Higher Education and Scientific Research, Iraq (Research & Development Directorate)
- **contents:** National host of Iraqi journals incl. Iraqi Journal of Agricultural Sciences, Tikrit Journal for Agricultural Sciences (DOAJ-listed) and other agriculture/veterinary journals (e.g. Basrah, Kufa, Diyala, Mosul colleges); many Arabic-language papers
- **size:** Dozens of agriculture/veterinary journals (count unclear)
- **format:** PDF
- **license:** Per journal (IJAS CC BY 4.0; others vary)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Iraq/Syria share Euphrates-Tigris agro-ecology, livestock diseases
- **quality notes:** Licence must be checked per journal; variable quality
- **ml use:** Harvest Arabic abstracts/full text from CC-licensed journals for pretraining and veterinary RAG
- **source page:** https://doaj.org/toc/2664-0597
- **found in batch:** 4 Arabic text corpora

### Jordan Journal of Agricultural Sciences (المجلة الأردنية في العلوم الزراعية)

- **url:** https://jjournals.ju.edu.jo/index.php/jjas
- **publisher:** University of Jordan (Deanship of Scientific Research)
- **contents:** Peer-reviewed agricultural research from Jordan/Levant; OJS archive with LOCKSS year archives (2021, 2022, 2025) and issue PDF downloads; has Copyright & Licensing and Data Sharing policy pages
- **size:** Multi-volume archive; count unclear
- **format:** PDF via OJS
- **license:** unclear - Copyright page exists but returned an access-denied page to this environment
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - Levant agro-climate identical to southern Syria (Hauran, Daraa)
- **quality notes:** Site blocked automated access (URL rejected) - verify licence manually
- **ml use:** Levantine research RAG once licence verified
- **source page:** https://jjournals.ju.edu.jo/index.php/jjas/gateway/lockss?year=2021
- **found in batch:** 4 Arabic text corpora

### Egyptian Knowledge Bank (EKB) journal platform - agricultural journals (e.g. Alexandria Journal of Agricultural Sciences; Journal of Plant Protection and Pathology)

- **url:** https://alexja.journals.ekb.eg/journal/about
- **publisher:** Egyptian universities via Egyptian Knowledge Bank (journals.ekb.eg)
- **contents:** Large set of Egyptian agriculture, plant protection, soil, food science and veterinary journals hosted at *.journals.ekb.eg; e.g. Alexandria Journal of Agricultural Sciences (Arabic or English articles, CC BY-NC-SA 4.0, open access); Journal of Plant Protection and Pathology (Vol. 15 2024, PDFs per article)
- **size:** Dozens of agri/vet journals, tens of thousands of articles (exact unclear)
- **format:** PDF + HTML abstracts
- **license:** Per journal; Alexandria J. Agric. Sci. = CC BY-NC-SA 4.0; JPPP licence not shown
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Egyptian conditions (irrigated Nile) differ, but pests, livestock diseases and many crops overlap
- **quality notes:** Mostly English-language articles with Arabic summaries; licence varies by journal
- **ml use:** Arabic summaries for bilingual terminology; RAG for pest/vet topics
- **source page:** https://jppp.journals.ekb.eg/issue_45446_47467.html
- **found in batch:** 4 Arabic text corpora

### ASJP (Algerian Scientific Journal Platform) - agriculture journals

- **url:** https://asjp.cerist.dz/en/PresentationRevue/53
- **publisher:** CERIST (Algeria); journals from Algerian universities (e.g. 'Agriculture', Université Ferhat Abbas Sétif 1)
- **contents:** Open-access Algerian journals incl. 'Agriculture' (EISSN 2588-2155; 16 issues, 113 articles in French/English/Arabic), Agropastoralis Scientia, Agronomy and Biological Sciences Insights and others
- **size:** Several agri journals; ~100+ articles each
- **format:** PDF
- **license:** Open access stated; licence not stated on journal page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low-medium - Maghreb semi-arid cereals/olive/sheep comparable; French-heavy
- **quality notes:** Arabic share small; mixed languages
- **ml use:** Minor supplementary Arabic/French corpus for cereals, olive, agropastoralism
- **source page:** https://asjp.cerist.dz/en/PresentationRevue/960
- **found in batch:** 4 Arabic text corpora

### e-Marefa (دار المنظومة / المعرفة) Arabic academic database

- **url:** https://www.emarefa.net
- **publisher:** e-Marefa (commercial Arabic database provider)
- **contents:** ~2.2 million records: Arabic academic/statistical journals, Arabic dissertations, e-books, research reports, conference reports; includes Arab agricultural journals and theses though the MENAlib description does not list agriculture
- **size:** ~2,200,000 records (all subjects)
- **format:** PDF/HTML behind licence
- **license:** Commercial subscription (institutional IP/VPN or licensed accounts)
- **commercial reuse:** no
- **redistribution:** no
- **syria relevance:** medium - indexes Syrian university journals and theses
- **quality notes:** Paywalled; useful for discovery of Syrian theses, not for training without a licence agreement
- **ml use:** Discovery/bibliography only unless a data licence is negotiated
- **source page:** https://www.menalib.de/english/digital-resources/licensed-databases/e-marefa/
- **found in batch:** 4 Arabic text corpora

### Al-Baath (Homs) University Journal - Agricultural Engineering & Biotechnology Series (مجلة جامعة البعث - سلسلة الهندسة الزراعية والتقانة الحيوية)

- **url:** https://journal.albaath-univ.edu.sy/index.php/Agri/issue/download/5/3
- **publisher:** Al-Baath University, Homs, Syria
- **contents:** Arabic research articles with English abstracts, e.g. Vol. 43 No. 9 (2021): durum wheat hybrid genetics, peach cv. Alberta storage, saffron organic fertilisation & urea, winter pruning of Halwani grapevines in Al-Suwayda
- **size:** Vol. 43 (2021); issue PDFs ~150 pages; total count unclear
- **format:** PDF (whole-issue) via OJS
- **license:** Not shown
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - central Syria (Homs, Hama, Suwayda) trials with local cultivars
- **quality notes:** Whole-issue PDFs; licence not stated - contact journal
- **ml use:** RAG on Syrian cultivar-specific findings; terminology
- **source page:** https://journal.albaath-univ.edu.sy/index.php/Agri/issue/download/5/3
- **found in batch:** 4 Arabic text corpora

### Journal of Aleppo University Research in Liberated Areas (NW Syria)

- **url:** https://journal.uoaleppo.net/en/?p=589
- **publisher:** University of Aleppo in the liberated areas (NW Syria)
- **contents:** Quarterly peer-reviewed multidisciplinary Arabic journal; includes agricultural research from the university's agriculture faculty in NW Syria (extent of agri content unclear)
- **size:** unclear
- **format:** PDF/HTML
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - NW Syria (Idlib/Aleppo countryside) conditions
- **quality notes:** Agricultural share and archive not confirmed
- **ml use:** Possible NW-Syria specific RAG content
- **source page:** https://journal.uoaleppo.net/en/?p=589
- **found in batch:** 4 Arabic text corpora

### AOAD 'Agriculture and Development in the Arab World' journal and AOAD monthly newsletter (Arabic)

- **url:** https://aoad.org/priod_en.htm
- **publisher:** Arab Organization for Agricultural Development (AOAD), League of Arab States
- **contents:** Arabic periodical 'Agriculture and Development in the Arab Countries' (since 1982, now twice yearly), monthly Arabic newsletter since 1993, annual Arab food security and agricultural development reports, seminar/training proceedings
- **size:** 40+ years of issues (counts unclear)
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - pan-Arab policy and development, Syria included
- **quality notes:** Policy/economics register more than field advice (AOAD statistics yearbook already catalogued separately)
- **ml use:** Background RAG on Arab agricultural policy and food security; Arabic economic terminology
- **source page:** https://aoad.org/priod_en.htm
- **found in batch:** 4 Arabic text corpora

## livestock (1)

### Gridded Livestock of the World v3 (GLW3) - sheep, goats, cattle densities 2010

- **url:** https://doi.org/10.7910/DVN/BLWPZN
- **publisher:** Gilbert, Nicolas, Cinardi, Van Boeckel, Vanwambeke, Wint, Robinson (2018); Harvard Dataverse
- **contents:** Global 5 arc-minute (~10 km) rasters of animal numbers per pixel for 2010 (sheep, goats, cattle and other species).
- **size:** unclear
- **format:** GeoTIFF
- **license:** not stated on mirror page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Syrian Awassi sheep and goats are central to steppe livelihoods; pre-war distribution baseline
- **quality notes:** 2010 pre-war; coarse; GLW4 not checked.
- **ml use:** Livestock-density context for fodder/grazing advice; covariate for rangeland degradation and burned-stubble analyses.
- **source page:** https://africa-knowledge-platform.ec.europa.eu/dataset/gridded-livestock-world-sheep
- **found in batch:** 2 HDX and remote sensing

## market_prices (1)

### Syrian Arab Republic - Market Price Index (Assistance Coordination Unit)

- **url:** https://response.reliefweb.int/whole-syria/data?page=5
- **publisher:** Assistance Coordination Unit (ACU)
- **contents:** Prices of basic market items over time by governorate with cross-region comparisons (mainly northern Syria).
- **size:** unclear
- **format:** unclear
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - NW/N Syria price coverage
- **quality notes:** Posted 22 Jul 2024; HDX page not opened.
- **ml use:** Supplement WFP prices for northern governorates in the assistant's price tool.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=5
- **found in batch:** 2 HDX and remote sensing

## other (16)

### FAO Hand-in-Hand Geospatial Platform / Agro-informatics Platform

- **url:** https://www.fao.org/hih-geospatial-platform/about/en
- **publisher:** FAO
- **contents:** Over 2 million geospatial and statistical data layers (remote sensing, FAOSTAT time series for 245+ countries since 1961), visualization at global to subnational level; hosts GIEWS ASI layers and Desert Locust datasets.
- **size:** 2M+ layers
- **format:** Web map services/catalogue (details not on page)
- **license:** Not stated on page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - aggregator including Syria layers
- **quality notes:** Discovery portal rather than a single dataset.
- **ml use:** Discovery of geospatial layers; tool integration for a live agent.
- **source page:** https://www.fao.org/hih-geospatial-platform/about/en
- **found in batch:** 1 core hubs

### ICARDA MELDATA Syria station datasets: Awassi sheep milk & reproduction, Tel Hadya 2002-2011

- **url:** https://hdl.handle.net/20.500.11766.1/FK2/XVSDSU
- **publisher:** ICARDA (MELDATA)
- **contents:** Experimental Awassi flock records (Syrian Awassi, Turkish Ceylanpinar and crosses): milk yield, lactation length, fat, protein, solids, lamb birth and weaning weights, 2002-2011.
- **size:** Not stated
- **format:** Dataverse tabular
- **license:** Not stated on AGRIS page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - livestock component of Syrian mixed farming
- **quality notes:** Livestock, not crops; station data.
- **ml use:** Grounding for sheep husbandry questions common among Syrian agro-pastoralists.
- **source page:** https://agris.fao.org/search/en/records/6878f05a0868163a2f7562a5
- **found in batch:** 1 core hubs

### Pistachio Image Dataset (Kirmizi & Siirt varieties, Selcuk University)

- **url:** https://data.mendeley.com/datasets/h7pf57cgg9/1
- **publisher:** Murat Koklu et al. (Selcuk University)
- **contents:** 2,148 pistachio nut images (1,232 Kirmizi, 916 Siirt) plus 16 extracted features.
- **size:** 2,148 images
- **format:** Images + feature tables
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - pistachio is a key Syrian tree crop (Aleppo pistachio), varieties not Syrian
- **quality notes:** Variety classification, not disease.
- **ml use:** Nut quality/variety vision experiments; limited for advisory.
- **source page:** https://data.mendeley.com/datasets/h7pf57cgg9/1
- **found in batch:** 1 core hubs

### FAO Geospatial Unit orchard damage assessment method (Gaza 2025 example: VHR before/after + 500 sample points)

- **url:** https://openknowledge.fao.org/server/api/core/bitstreams/a7e3cfbd-1df8-4a42-bf60-c770f036f68b/content
- **publisher:** FAO Land and Water Division, Geospatial Unit
- **contents:** Map/report of damage to olive and other tree plantations in Gaza as of 28 Sep 2025: WorldView-2 (2021) baseline vs Pleiades (Aug-Sep 2025), 500 random sample points on plantations, proportions scaled to governorate totals (e.g., olive orchards 90.3% damaged). Not Syria.
- **size:** PDF map
- **format:** PDF
- **license:** unclear (FAO publications are often CC BY-NC-SA 3.0 IGO - not verified)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low (data) / high (method) - same sample-based approach could estimate olive loss in Afrin/Idlib
- **quality notes:** Satellite-only, not field validated.
- **ml use:** Template for an unbiased sample-based estimate of 'lost trees' in Syria to complement pixel classifiers (area estimation with confidence intervals).
- **source page:** https://openknowledge.fao.org/server/api/core/bitstreams/a7e3cfbd-1df8-4a42-bf60-c770f036f68b/content
- **found in batch:** 2 HDX and remote sensing

### UNOSAT earthquake damage assessments for NW Syria (EQ20230206SYR, e.g., Jindires, A'zaz)

- **url:** https://geo.btaa.org/catalog/0db2bf24-47f2-4c51-bfa5-941e8a5b464b
- **publisher:** UNOSAT (UNITAR) - records mirrored on BTAA Geoportal / HDX
- **contents:** Building damage points from Pleiades VHR (e.g., Jindires & surroundings 10 Feb 2023: 17 locations, 310 damaged + 470 potentially damaged structures; A'zaz 9 Feb 2023); UNOSAT preliminary comprehensive damage report March 2023.
- **size:** unclear
- **format:** Map PDF + vector points (formats not stated)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Afrin/Jindires is an olive heartland; damage to farm buildings/processing
- **quality notes:** Preliminary, not field validated.
- **ml use:** Context layer for earthquake-affected farming communities; not training labels for fields.
- **source page:** https://geo.btaa.org/catalog/0db2bf24-47f2-4c51-bfa5-941e8a5b464b
- **found in batch:** 2 HDX and remote sensing

### USGS ShakeMap data for the 6 Feb 2023 Turkiye-Syria earthquakes (HDX)

- **url:** https://response.reliefweb.int/whole-syria/data?page=9
- **publisher:** United States Geological Survey
- **contents:** ShakeMap shaking-intensity layers for the M7.8 earthquake affecting NW Syria.
- **size:** unclear ('Download + 4 more')
- **format:** GIS rasters/vectors (exact unclear)
- **license:** unclear on page (USGS products typically public domain - not verified)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low-medium - earthquake exposure of NW Syrian farmland and irrigation (wells, canals)
- **quality notes:** Seen in ReliefWeb listing only.
- **ml use:** Covariate for post-earthquake crop/infrastructure damage analyses.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=9
- **found in batch:** 2 HDX and remote sensing

### FAO Geospatial analysis on Lebanon's vegetation cover (2023 land cover, 2019-2024 change)

- **url:** https://www.fao.org/agroinformatics/training-and-resources/data-sets/data-set-detail/geospatial-analysis-on-lebanon-s-vegetation-cover/en
- **publisher:** FAO (Agro-informatics Platform)
- **contents:** Nine layers: land cover, crop categories, negative vegetation change in cropland, field crops, grapes, olives, cereals, fruit orchards, forests; Sentinel-2 10 m; 2023 baseline vs Oct 2024; no field validation.
- **size:** 9 raster datasets
- **format:** Web map app (download options unclear)
- **license:** Not stated on page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Medium – method and crop-class legends transferable; border areas.
- **quality notes:** Unvalidated classification.
- **ml use:** Pretraining/transfer for crop-type mapping in Levant.
- **source page:** https://www.fao.org/geospatial/news/news-detail/geospatial-analysis-on-lebanon-s-vegetation-cover-is-now-available-on-agroinformatics-platform/en
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### FloraLebanon (FL) plant image dataset

- **url:** https://scholarworks.aub.edu.lb/items/c784c800-bcfe-48f5-975b-ea1f78b0f938
- **publisher:** American University of Beirut (ScholarWorks)
- **contents:** Images of wild plants (whole plant, leaves, stems, flowers, fruits, habitat) from 27 expeditions in Shouf Biosphere Reserve (Apr–Dec 2024); metadata with scientific, common and Arabic names.
- **size:** unclear
- **format:** Images + Excel metadata
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Low-medium – Levantine flora incl. weeds and medicinal plants; Arabic plant names.
- **quality notes:** No download link on record page.
- **ml use:** Arabic plant-name lexicon; weed/wild plant ID pretraining.
- **source page:** https://scholarworks.aub.edu.lb/items/c784c800-bcfe-48f5-975b-ea1f78b0f938
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### The Arabic Pile - Medical subset (premio-ai/TheArabicPile_Medical)

- **url:** https://huggingface.co/datasets/premio-ai/TheArabicPile_Medical
- **publisher:** premio-ai
- **contents:** Medical-domain Arabic text subset of 'The Arabic Pile' (13 subsets, MSA plus Levantine, North African and Egyptian dialects)
- **size:** 10K-100K rows
- **format:** Parquet
- **license:** cc-by-nc-4.0
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** low (general medical); Levantine dialect coverage claimed for the Pile overall
- **quality notes:** Web-derived; no agriculture subset identified; check for overlap with other sources
- **ml use:** Domain-adjacent Arabic pretraining for health/poisoning/zoonosis vocabulary
- **source page:** https://huggingface.co/datasets/premio-ai/TheArabicPile_Medical
- **found in batch:** 4 Arabic text corpora

### FineWeb2 North Levantine Arabic (apc_Arab) extract

- **url:** https://huggingface.co/datasets/Omartificial-Intelligence-Space/FineWeb2-North-Levantine-Arabic
- **publisher:** Omartificial-Intelligence-Space (extract of HuggingFaceFW/fineweb-2)
- **contents:** North Levantine Arabic (apc_Arab) web text from FineWeb2 - the dialect family spoken in Syria/Lebanon
- **size:** ~221K rows
- **format:** Parquet
- **license:** odc-by (inherits FineWeb2 terms; underlying web content subject to source rights)
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** medium - Syrian/Lebanese dialect; not agriculture specific, can be keyword-filtered for farming vocabulary
- **quality notes:** Web crawl, noisy; language-ID for dialects imperfect
- **ml use:** Dialect adaptation; mine farming-related dialect sentences by keyword (زيتون، قمح، رش، سماد، غنم) to build colloquial query set
- **source page:** https://huggingface.co/datasets/Omartificial-Intelligence-Space/FineWeb2-North-Levantine-Arabic
- **found in batch:** 4 Arabic text corpora

### FineWeb2 - Standard Arabic (arb_Arab) subset

- **url:** https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- **publisher:** Hugging Face (HuggingFaceFW)
- **contents:** Large filtered Common Crawl web corpus with per-language subsets including arb_Arab (MSA) and apc_Arab; can be filtered for agricultural content
- **size:** Very large (multi-billion-token Arabic subset); exact Arabic size unclear from listing
- **format:** Parquet
- **license:** odc-by (per FineWeb2; underlying content subject to Common Crawl terms)
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** medium - contains Arabic agricultural websites, forums, news; needs topic filter
- **quality notes:** Web crawl; requires agriculture classifier and dedup; quality varies
- **ml use:** Build an Arabic agriculture web sub-corpus via keyword/classifier filtering for continued pretraining
- **source page:** https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- **found in batch:** 4 Arabic text corpora

### Wikipedia Arabic dump (wikimedia/wikipedia, config 20231101.ar)

- **url:** https://huggingface.co/datasets/wikimedia/wikipedia
- **publisher:** Wikimedia Foundation
- **contents:** Cleaned Arabic Wikipedia articles; includes agriculture, plants, crops, pests, livestock and veterinary articles (تصنيف:زراعة and subcategories)
- **size:** ~1.2M Arabic articles in full dump; agriculture share unclear
- **format:** Parquet
- **license:** CC BY-SA 3.0/4.0 and GFDL
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - Arabic names of crops/pests/diseases, some Syrian agriculture articles
- **quality notes:** Encyclopaedic, uneven depth in Arabic; share-alike obligations for derived text datasets
- **ml use:** Retrieval backbone for definitions; terminology mapping Arabic<->Latin names; filter by category tree for agriculture
- **source page:** https://huggingface.co/datasets/wikimedia/wikipedia
- **found in batch:** 4 Arabic text corpora

### International Olive Council multilingual glossary (Arabic) and Arabic IOC guidelines

- **url:** https://www.internationaloliveoil.org/glossary/page/115/?lang=ar
- **publisher:** International Olive Council (IOC), Madrid
- **contents:** Arabic-language glossary of olive growing and olive oil terms (144 archive pages, ~8 terms each on sampled page: cultivation models, pest protection, sustainable agriculture, soil water potential, pruning & training, mechanical pruning), parallel English/French/Italian/Spanish; Arabic IOC guidelines e.g. good practices for storage of olive and olive-pomace oils (COI/BPS/Doc.1, 2018, ~4 p.)
- **size:** ~1,000+ glossary terms (estimate from 144 pages x ~8); several Arabic guideline PDFs
- **format:** HTML glossary; PDF
- **license:** Copyright International Olive Council; no open licence stated
- **commercial reuse:** no
- **redistribution:** no
- **syria relevance:** very high - olive is Syria's main tree crop
- **quality notes:** Authoritative multilingual terminology; reuse needs IOC permission
- **ml use:** Arabic-English olive terminology alignment; retrieval definitions; reviewer reference for olive oil quality/storage
- **source page:** https://internationaloliveoil.org/wp-content/uploads/2024/09/COI-BPS-Doc.-1-2018-AR-rev-VF.pdf
- **found in batch:** 4 Arabic text corpora

### Syrian Arabic agricultural news coverage (Enab Baladi, Syria TV, SANA economy, Rozana) - web corpus

- **url:** https://www.syria.tv/tag/%D8%A7%D9%84%D8%B2%D8%B1%D8%A7%D8%B9%D8%A9-%D9%81%D9%8A-%D8%B3%D9%88%D8%B1%D9%8A%D8%A7
- **publisher:** Syrian news outlets (Enab Baladi, Syria TV, SANA, Rozana FM)
- **contents:** Arabic news articles tagged agriculture in Syria: wheat variety approvals (e.g. new durum wheat varieties announced by GCSAR), seed subscription campaigns in Idlib, rainfed farming, drought, input prices, farmer conditions in NW/NE Syria; Rozana also publishes English features on farmers
- **size:** Thousands of articles (unclear)
- **format:** HTML
- **license:** Copyright of each outlet
- **commercial reuse:** no
- **redistribution:** no
- **syria relevance:** very high - current Syrian agricultural events, prices, policy, variety releases
- **quality notes:** Journalistic, time-sensitive; copyright - use only for retrieval/links or with agreements; political framing varies by outlet
- **ml use:** Up-to-date retrieval of news facts (with links); topic discovery; realistic farmer concerns for evaluation prompts
- **source page:** https://www.enabbaladi.net/769682/اعتماد-أصناف-قمح-قاسية-مقاومة-للأمراض/
- **found in batch:** 4 Arabic text corpora

### FAO Terminology Portal (FAOTERM) - multilingual collections incl. Arabic interface (FAOTERM, phytosanitary glossary, desert locust, water, fisheries, WFPTERM)

- **url:** https://www.fao.org/faoterm/collections/en
- **publisher:** FAO Language Branch
- **contents:** Ten terminology collections: Aquaculture, Aquatic species, Desert locust, FAOTERM general database, FAO Structure, Fire management, Fisheries, Phytosanitary glossary, Water, WFPTERM; portal available in Arabic (faoterm/ar)
- **size:** Entry counts not stated
- **format:** Web database
- **license:** No licence stated; FAO Terms and Conditions
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - standard Arabic equivalents for technical terms (phytosanitary, water, locust)
- **quality notes:** No bulk export found; complements AGROVOC (already catalogued)
- **ml use:** Terminology normalisation and glossary-constrained translation; reviewer look-ups
- **source page:** https://www.fao.org/faoterm/ar/?defaultCollId=1
- **found in batch:** 4 Arabic text corpora

### SYRA - Syrian Arabic speech dataset for ASR & TTS (Overtech/syrian-arabic-speech-dataset)

- **url:** https://huggingface.co/datasets/Overtech/syrian-arabic-speech-dataset
- **publisher:** Overtech
- **contents:** Syrian-dialect Arabic audio recordings aligned with transcripts for ASR and TTS; companion synthetic set Overtech/SYRIA-GENSPEECH (CC BY 4.0, 1K-10K)
- **size:** 10K-100K clips
- **format:** Parquet (audio + text)
- **license:** other (see card)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high for a voice channel - Syrian dialect speech; not agriculture-specific
- **quality notes:** Licence 'other' must be read; domain mismatch with farming vocabulary
- **ml use:** Fine-tune Arabic ASR for voice questions from Syrian farmers; TTS for spoken answers
- **source page:** https://huggingface.co/datasets/Overtech/syrian-arabic-speech-dataset
- **found in batch:** 4 Arabic text corpora

## pest_disease_reference (18)

### Lebanon registered pesticides search database

- **url:** http://pesticides.agriculture.gov.lb/Search/
- **publisher:** Ministry of Agriculture, Lebanon – Plant Pharmacy department
- **contents:** One row per product/crop/pest: product type (herbicide, insecticide/acaricide, fungicide, fumigant, biological), active ingredient (Arabic+English, concentration), formulation code, crop, target pest/disease, dose, waiting period (pre-harvest interval), WHO toxicity class and hazard ratings.
- **size:** Large (page text ~120k characters)
- **format:** HTML search interface, no export seen
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – crop×pest×active-ingredient×dose×PHI table in Arabic for Levantine crops; can ground pesticide recommendations (must be cross-checked against Syrian registration).
- **quality notes:** Official registry; columns partly unlabeled in text extraction.
- **ml use:** Structured lookup tool for the assistant (crop+pest → registered actives and PHI); validation set for reviewers; entity list of Arabic pest names.
- **source page:** https://www.agriculture.gov.lb/Subjects/Plant-Resources/Plant-Pharmacy
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Lebanon permitted and banned pesticides lists

- **url:** https://www.agriculture.gov.lb/Subjects/Plant-Resources/Plant-Pharmacy/الادوية-الزراعية-المسموحة
- **publisher:** Ministry of Agriculture, Lebanon
- **contents:** Registered pesticides PDF dated 14 May 2026; separate banned-pesticides page; pesticide committee minutes.
- **size:** unclear
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – banned list helps the assistant avoid recommending banned actives.
- **quality notes:** Recent (2026).
- **ml use:** Safety guardrail list (banned actives); lookup.
- **source page:** https://www.agriculture.gov.lb/Subjects/Plant-Resources/Plant-Pharmacy
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Arab Journal of Plant Protection (AJPP) archive 1983–2026

- **url:** https://www.arabjournalpp.org/archival-issues/
- **publisher:** Arab Society for Plant Protection
- **contents:** Peer-reviewed plant protection research (entomology, pathology, virology, nematology, weeds, pesticides) from Arab countries incl. Syria; Arabic and English articles; 114 issue entries Vol 1 (1983) – Vol 44 (Sept 2026) incl. 5 special issues.
- **size:** 114 issues (article count not stated; likely 1,500+)
- **format:** Web issue pages/PDF (download availability not confirmed on archive page)
- **license:** Described as open access; no licence statement found
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – decades of Syrian/ICARDA pest and disease records, Arabic scientific writing.
- **quality notes:** Indexed in CABI, AGRIS; editors from CNRS Lebanon, ICARDA, Aleppo University. [Also described in batch 4 Arabic text corpora: Best regional peer-reviewed pest/disease source; confirm full-text access and licence with ASPP before bulk use]
- **ml use:** Arabic/English domain corpus for RAG and terminology; expert-level reference for reviewers; pest-host-region fact extraction.
- **source page:** https://arabjournalpp.org/
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Arab & Near East Plant Protection Bulletin (ANEPPB / ANEPPNEL)

- **url:** https://asplantprotection.org/en/category/aspp-newsletter/
- **publisher:** Arab Society for Plant Protection with FAO Regional Office for Near East
- **contents:** 3 issues/year: new/invasive pest reports by country, research highlights, thesis abstracts, FAO activities (red palm weevil, fall armyworm, locust), national plant protection reports (e.g. Jordan Q1-2026), Syria items (olive psyllid 2026; ICARDA seed health in Syria).
- **size:** ~99 issues
- **format:** PDF (English; Arabic pages)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – regional new pest records, early warning.
- **quality notes:** Timely; good for 'what's new' pest alerts.
- **ml use:** Event extraction (pest, country, date); alert knowledge base updates.
- **source page:** https://asplantprotection.org/en/issue-98-2-august-2026/
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### ASPP country pest records archive (incl. 1968 Syrian list of recorded insects and mites)

- **url:** https://asplantprotection.org/%d9%85%d8%b3%d8%b1%d8%af-%d8%a7%d9%84%d8%a2%d9%81%d8%a7%d8%aa-%d9%88-%d8%a7%d9%84%d8%a7%d8%b9%d8%af%d8%a7%d8%a1-%d8%a7%d9%84%d8%ad%d9%8a%d9%88%d9%8a%d8%a9-%d9%88%d9%85%d8%b3%d8%a8%d8%a8%d8%a7%d8%aa/
- **publisher:** Arab Society for Plant Protection
- **contents:** 9 reference PDFs by country: Lebanon (3, incl. 2011-12 citrus pest/disease survey), Egypt (parasitoid records 1905-2018), Iraq (3, incl. 1943 Coccoidea survey), Syria (1968 list of recorded insects and mites).
- **size:** 9 PDFs
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – historical Syrian pest checklist.
- **quality notes:** Old documents; scanned likely.
- **ml use:** Pest checklist/entity list for Syria; OCR needed.
- **source page:** https://asplantprotection.org/
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Arab Congress of Plant Protection abstract books (13th Hammamet 2022, 14th Algiers 2025)

- **url:** https://repo.mel.cgiar.org/items/ca59d3e2-f66d-4394-84b1-de0b88a41d08
- **publisher:** Arab Society for Plant Protection / ICARDA MEL repository
- **contents:** Abstracts of several hundred papers per congress on plant protection across Arab countries (earlier congresses: 405 papers in 2014, 298 in 2017 per ASPP report).
- **size:** Hundreds of abstracts per book
- **format:** PDF
- **license:** Not checked (MEL item page not fetched)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – current Arab plant-protection research incl. Syria.
- **quality notes:** Abstract-level.
- **ml use:** Topic/pest trend mining; RAG.
- **source page:** https://repo.mel.cgiar.org/items/1f9582c2-9319-44a8-8d65-b8a1d7e00a27
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### TAGEM crop IPM technical instructions (Entegre Mücadele Teknik Talimatları) series

- **url:** https://www.tarimorman.gov.tr/TAGEM/Belgeler/Entegre/Zeytin%20Entegre%20M%C3%BCcadele%20Teknik%20Talimat%C4%B1.pdf
- **publisher:** TAGEM Plant Health Research Department, Türkiye Ministry of Agriculture and Forestry
- **contents:** Per-crop IPM manuals: olive (2022, ~70+ pp; olive fly thresholds ~1% table / 3-4% oil olives, leaf spot, psyllids, scales, Verticillium, olive knot, sampling methods, sprayer calibration, product annex), chickpea, rice, walnut, wheat, cotton, maize, greenhouse (library records), etc. Each pest: description, biology, damage, hosts, natural enemies, cultural/biological/biotechnical/chemical control.
- **size:** Dozen+ PDFs, ~50-100 pp each
- **format:** PDF (Turkish)
- **license:** Not stated (government publication)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – same crops and pests as northern Syria; includes action thresholds rarely found elsewhere.
- **quality notes:** Authoritative, recent (2017-2022). Turkish – translation needed.
- **ml use:** Translate → Arabic RAG knowledge; extract structured pest-threshold-control tables; reviewer reference.
- **source page:** https://www.tarimorman.gov.tr/TAGEM/Sayfalar/Detay.aspx?SayfaId=29
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### TAGEM Plant disease and pest control technical instructions (Zirai Mücadele Teknik Talimatları)

- **url:** https://www.tarimorman.gov.tr/TAGEM/Belgeler/Bitki%20Hastal%C4%B1klar%C4%B1%20Zirai%20M%C3%BCcadele%20Teknik%20Talimatlar%C4%B1.pdf
- **publisher:** TAGEM Plant Health Research Department
- **contents:** Plant diseases volume: 32 entries (31 diseases/disorders) – pome/stone fruit, walnut, pomegranate, citrus, strawberry, watermelon, pea, lentil, chickpea, wheat & barley, potato, onion/garlic, greenhouse vegetables; template: biology, symptoms & distribution, hosts, cultural and chemical control (timing, products, doses). Companion fruit-pest volume.
- **size:** ~80 pp (diseases vol.) + pest volumes
- **format:** PDF (Turkish)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high.
- **quality notes:** Consistent template → easy structuring.
- **ml use:** Structured disease KB; translation to Arabic; symptom→disease diagnostic Q&A generation.
- **source page:** https://www.tarimorman.gov.tr/TAGEM/Menu/28/Yayinlar_veriler
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Türkiye Plant Protection Products database (Bitki Koruma Ürünleri Veri Tabanı)

- **url:** https://apps.apple.com/us/app/id1106805282
- **publisher:** Türkiye Ministry of Agriculture and Forestry (GKGM)
- **contents:** Licensed plant protection products with licence info, use instructions, active ingredients, target pests and crops; company search; offline app. Banned active ingredients list on ministry site.
- **size:** unclear (national registry)
- **format:** Mobile app / web
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – Turkish-brand products widely sold in NW Syria.
- **quality notes:** Official.
- **ml use:** Product-name ↔ active ingredient lookup for answers; safety guardrails.
- **source page:** https://www.tarimorman.gov.tr/GKGM/Menu/87/Bitki-Koruma-Urunleri
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Plant Protection Bulletin (Bitki Koruma Bülteni) archive 1952–2026

- **url:** https://dergipark.org.tr/en/pub/bitkorb
- **publisher:** Türkiye Ministry of Agriculture and Forestry (founded by Plant Protection Central Research Institute)
- **contents:** Plant protection research: pests, diseases, weeds, natural enemies, pesticide residues, application equipment; Vol 66 (2026).
- **size:** 66 volumes
- **format:** PDF on DergiPark (English; older Turkish)
- **license:** Open access; licence not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – new pest records and control trials in Turkey incl. SE Anatolia.
- **quality notes:** Scopus indexed.
- **ml use:** Reference corpus; pest-distribution facts.
- **source page:** https://dergipark.org.tr/en/pub/bitkorb
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### EPPO Global Database – Syria and neighbours pest presence lists

- **url:** https://gd.eppo.int/country/SY/organisms
- **publisher:** EPPO
- **contents:** Syria: 170 organism entries (158 present, 12 absent, e.g. Helicoverpa armigera, Bemisia tabaci, Ceratitis capitata, Trogoderma granarium, ToBRFV); equivalent pages for Iraq, Jordan, Lebanon, Türkiye; pest datasheets, host lists, EPPO codes.
- **size:** 170 records for Syria; global DB ~100k+ taxa codes
- **format:** Web; CSV/Excel export; EPPO codes files
- **license:** EPPO Codes: open licence with attribution; other data terms unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – authoritative pest presence list for Syria.
- **quality notes:** Regulated/quarantine-pest focus; common field pests partly missing.
- **ml use:** Entity normalisation (scientific names, EPPO codes); pest-by-country validation for answers.
- **source page:** https://gd.eppo.int/country/SY
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### IPPC national reporting pages (Lebanon, Jordan, Syria, Iraq, Türkiye): pest reports and regulated pest lists

- **url:** https://ippc.int/countries/lebanon
- **publisher:** IPPC Secretariat (FAO) / national NPPOs
- **contents:** Per country: NPPO description, phytosanitary legislation, entry points, pest reports, regulated pest lists (e.g. Lebanon 'pest list for propagating material' 2015), pest status and emergency actions.
- **size:** Varies by country
- **format:** Web pages + PDFs
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – official pest status/quarantine lists for neighbours.
- **quality notes:** Completeness varies; some lists old.
- **ml use:** Quarantine-pest lists for guardrails and alerts.
- **source page:** https://www.ippc.int/en/countries/lebanon/reportingobligation/2015/03/pest-list-for-propagating-material
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Türkiye province-level plant protection product use statistics (2021–2025)

- **url:** https://www.tarimorman.gov.tr/GKGM/Belgeler/DB_Bitki_Koruma_Urunleri/Istatistik/Il_Duzeyinde_BKU_Kullanim_Miktarlari_2025.pdf
- **publisher:** GKGM, Türkiye Ministry of Agriculture and Forestry
- **contents:** Annual pesticide use quantities by province (file titles for 2021, 2024, 2025 seen in search).
- **size:** Annual PDFs
- **format:** PDF
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Low-medium – indicates pesticide pressure in border provinces.
- **quality notes:** Not opened; contents inferred from title only.
- **ml use:** Context only.
- **source page:** search
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Yemeni 'smart agricultural expert' PlantVillage / PlantDoc+IP102 mirrors with Arabic cards (Omarrs11)

- **url:** https://huggingface.co/datasets/Omarrs11/PlantVillage-Original
- **publisher:** Omarrs11 (Yemen graduation project)
- **contents:** Mirrors of PlantVillage colour images and of PlantDoc + IP102 with Arabic-language dataset cards, built for an offline Arabic 'Yemeni agricultural expert' diagnosis system
- **size:** PlantVillage 10K-100K images; PlantDoc/IP102 mirror size unclear
- **format:** imagefolder / Arrow
- **license:** cc-by-4.0 (PlantVillage mirror); MIT tag on PlantDoc-Pests mirror (upstream licences apply)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Arabic-speaking region project; crops (tomato, potato) grown in Syria
- **quality notes:** Mirrors of well-known sets; not original data; Arabic text only in cards; check upstream licences (IP102, PlantDoc)
- **ml use:** Reference for an Arabic plant-diagnosis companion model; Arabic class-name mapping
- **source page:** https://huggingface.co/datasets/Omarrs11/PlantDoc-Pests
- **found in batch:** 4 Arabic text corpora

### ICARDA Arabic field guides to pests, diseases and parasitic weeds (faba bean insect pests; broomrape identification; others)

- **url:** https://repo.mel.cgiar.org/items/a7db79bb-3205-4f1f-a530-a2a9043b4f0e/full
- **publisher:** International Center for Agricultural Research in the Dry Areas (ICARDA)
- **contents:** Illustrated Arabic field guides: 'Field guide to the major insect pests of faba bean in the Nile Valley' (Arabic, 1986); 'Field guide to identification of broomrape/Orobanche' (Arabic translation, 1996); related guides exist in English/French/Persian (faba bean diseases, lentil diseases & pests, wheat & barley pests - French 1994, 95 p.)
- **size:** Each guide tens of pages; at least 2 Arabic guides confirmed
- **format:** PDF
- **license:** CC-BY-SA-4.0 (stated on both Arabic MEL records)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - faba bean, lentil and broomrape are key Syrian problems; authored at ICARDA Aleppo
- **quality notes:** Older (1986/1996) but taxonomy/identification still useful; pesticide advice may be outdated; share-alike licence - one of the few commercially reusable Arabic pest sources
- **ml use:** RAG + QA generation for pest identification; commercially usable SFT seed (with attribution/share-alike)
- **source page:** https://repo.mel.cgiar.org/items/465a2ec9-d4bc-4af3-a5d2-46f3c48a1899/full
- **found in batch:** 4 Arabic text corpora

### Ar-PlantVQA - Arabic visual question answering benchmark for crop disease diagnosis (Taif University)

- **url:** https://www.mdpi.com/2079-9292/16/1/178
- **publisher:** Taif University, Saudi Arabia (paper in Electronics, MDPI, Dec 2026)
- **contents:** 10,290 Arabic question-answer pairs over 9,033 PlantVillage images in 9 question categories; translated from PlantVillageVQA English annotations with GPT-4o, back-translated and filtered (Sentence-BERT similarity >= 0.80)
- **size:** 10,290 QA pairs / 9,033 images
- **format:** Images + QA text (format unclear)
- **license:** Article CC BY 3.0 per page metadata; dataset licence and release link not confirmed
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Arabic disease-diagnosis phrasing; PlantVillage crops (tomato, potato, grape, apple, pepper) grown in Syria
- **quality notes:** Machine-translated MSA; lab-background images; check data availability statement before use
- **ml use:** Arabic multimodal diagnosis evaluation; Arabic disease-name vocabulary; template for Syrian field-image VQA
- **source page:** https://www.mdpi.com/2079-9292/16/1/178
- **found in batch:** 4 Arabic text corpora

### CABI PlantwisePlus plant doctor training Modules 1-2 - Arabic edition

- **url:** https://blog.plantwise.org/2023/02/22/plantwise-training-materials-for-plant-doctors-now-available-in-11-languages
- **publisher:** CABI (PlantwisePlus programme)
- **contents:** Plant doctor curriculum in Arabic: Module 1 field diagnosis & plant clinic operations; Module 2 giving good pest-management advice to farmers; related training on pest management decision guides and plant health rallies; Arabic added for projects incl. potato value chain in Kurdistan Region of Iraq
- **size:** 2 core modules (page counts unclear)
- **format:** Training materials (format unclear)
- **license:** Not stated in announcement
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - diagnostic reasoning and advice-giving method directly transferable; Arabic
- **quality notes:** Authoritative method for structuring diagnosis (symptom -> cause -> advice); obtain files/licence from CABI
- **ml use:** Design of the assistant's diagnostic dialogue flow; reviewer rubric; SFT seed if licensed
- **source page:** https://blog.plantwise.org/2023/02/22/plantwise-training-materials-for-plant-doctors-now-available-in-11-languages
- **found in batch:** 4 Arabic text corpora

### Jordan Open Data - Agricultural warnings and guidelines (التحذيرات والارشادات الزراعية)

- **url:** https://www.opendata.gov.jo/en/dataset/agricultural-warnings-159-2018/resource/fe9fcaf3-c98c-4468-9a8b-a1c977850834
- **publisher:** Jordan Open Government Data portal (publisher field empty; agriculture sector)
- **contents:** XLSX of agricultural warnings/advisories (24 text columns, headers not labelled in data dictionary)
- **size:** ~12.5 KiB XLSX (small)
- **format:** XLSX
- **license:** Open Jordanian License
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** medium-high - Levant seasonal pest/weather warnings
- **quality notes:** Tiny and poorly documented; useful as example of seasonal advisory structure
- **ml use:** Template for seasonal alert content; few-shot examples
- **source page:** https://www.opendata.gov.jo/en/dataset/agricultural-warnings-159-2018/resource/fe9fcaf3-c98c-4468-9a8b-a1c977850834
- **found in batch:** 4 Arabic text corpora

## pest_images (4)

### ICARDA MELDATA Sunn Pest Project datasets (efficacy trials Tel Hadya 2004; bread wheat resistance screening 2004)

- **url:** https://hdl.handle.net/20.500.11766.1/FK2/SNVQOY
- **publisher:** ICARDA (MELDATA)
- **contents:** Trial data on integrated pest management of Sunn pest (Eurygaster integriceps) - efficacy trials at Tel Hadya (CABI study) and screening of bread wheat for resistance.
- **size:** Not stated
- **format:** Dataverse tabular (not images)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Sunn pest is a key wheat pest in Syria; trials at Tel Hadya (Aleppo)
- **quality notes:** Tabular trial data, not images; category chosen for pest relevance; 2004 data.
- **ml use:** Grounding for Sunn-pest management answers; evaluation facts.
- **source page:** https://krishi.icar.gov.in/ohs-2.3.1/index.php/record/view/658643 ; https://krishi.icar.gov.in/ohs-2.3.1/index.php/record/view/658602
- **found in batch:** 1 core hubs

### Image dataset of date palm leaves infected by Dubas insects (Iraq)

- **url:** https://data.mendeley.com/datasets/2nh364p2bc/2
- **publisher:** Mazin & Almayaly (University of Karbala)
- **contents:** 3,000 drone images, 4 classes: healthy, bugs only, honeydew only, mixed insects+honeydew (Ommatissus lybicus). Also on HF as Project-AgML/date_palm_leaf_disease_classification_iraq (CC BY 4.0).
- **size:** 3,000 images
- **format:** Images
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - neighbouring Iraq; dubas bug relevant to Euphrates valley palms
- **quality notes:** Drone perspective.
- **ml use:** Pest infestation severity classification.
- **source page:** https://data.mendeley.com/datasets/2nh364p2bc/2 ; https://huggingface.co/api/datasets/Project-AgML/date_palm_leaf_disease_classification_iraq
- **found in batch:** 1 core hubs

### IP102 insect pest recognition benchmark

- **url:** https://github.com/xpwu95/IP102
- **publisher:** Wu et al. (CVPR 2019)
- **contents:** 75,000+ images of 102 pest categories (hierarchical by crop), 19,000 with bounding boxes.
- **size:** 75K+ images
- **format:** Images (Google Drive / AliyunDrive)
- **license:** Free for academic usage; other uses require contacting author
- **commercial reuse:** no
- **redistribution:** unclear
- **syria relevance:** medium - includes cereal/fruit pests common to Syria
- **quality notes:** Long-tailed; web-sourced images.
- **ml use:** Pest identification model pre-training (academic only).
- **source page:** https://github.com/xpwu95/IP102
- **found in batch:** 1 core hubs

### FAO Desert Locust Information Service datasets (Locust Hub / Agro-informatics Platform)

- **url:** https://www.fao.org/agroinformatics/open-data-and-knowledge/data-sets/data-sets-detail/desert-locust-information-service---new-update/en
- **publisher:** FAO DLIS
- **contents:** Global locust observation data reported by affected countries, analysed with weather/habitat/satellite data; daily and period-aggregated datasets (last week to last year).
- **size:** Not stated
- **format:** Not stated (ArcGIS Locust Hub)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low - Syria occasionally affected by desert locust
- **quality notes:** Observation records, not images; category chosen for pest relevance.
- **ml use:** Alerting context for locust questions.
- **source page:** https://www.fao.org/agroinformatics/open-data-and-knowledge/data-sets/data-sets-detail/desert-locust-information-service---new-update/en
- **found in batch:** 1 core hubs

## plant_disease_images (10)

### CNN olive leaf dataset - Denizli, Turkey (sinanuguz/CNN_olive_dataset)

- **url:** https://github.com/sinanuguz/CNN_olive_dataset
- **publisher:** Sinan Uguz (GitHub)
- **contents:** 3,400 olive leaf images, 3 classes: Aculus olearius (olive bud mite), olive peacock spot, healthy; train/test RAR archives.
- **size:** 3,400 images
- **format:** JPEG in RAR
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - olive is Syria's main tree crop; same pests/diseases in E. Mediterranean
- **quality notes:** No license; single region; 3 classes only.
- **ml use:** Train/evaluate olive leaf disease classifier for photo-based diagnosis.
- **source page:** https://github.com/sinanuguz/CNN_olive_dataset ; https://arxiv.org/pdf/2610.35984
- **found in batch:** 1 core hubs

### Olive's Leaf Diseases (Roboflow Universe, baraah)

- **url:** https://universe.roboflow.com/baraah/olive-s-leaf-diseases-tvce5
- **publisher:** Baraah (Roboflow Universe)
- **contents:** 2,849 olive leaf images, 4 classes: healthy, Aculus olearius, olive knot, olive peacock spot; classification.
- **size:** 2,849 images
- **format:** Roboflow export formats
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - olive diseases relevant to Syria
- **quality notes:** Provenance of images not stated; may overlap other public olive sets.
- **ml use:** Olive disease classification training/eval.
- **source page:** https://universe.roboflow.com/baraah/olive-s-leaf-diseases-tvce5
- **found in batch:** 1 core hubs

### Combined olive disease image collection (Morocco + public sources; arXiv 2610.35984)

- **url:** https://arxiv.org/pdf/2610.35984
- **publisher:** Paper authors (Morocco)
- **contents:** 6,170 olive leaf images, 7 classes (healthy, Aculus olearius, peacock spot, olive leaf scorch, sooty mold, deficiency, virosis) combining Moroccan farm photos 2020-2024 with OQDS-GY, OliveLeafDiseaseDatasetTacna, Kaggle 'zeytin' and Turkish set.
- **size:** 6,170 images
- **format:** Not stated
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - broader olive class set; component sources listed
- **quality notes:** Combined set's availability not stated; use component datasets.
- **ml use:** Pointer to olive image sources and extended class taxonomy.
- **source page:** https://arxiv.org/pdf/2610.35984
- **found in batch:** 1 core hubs

### Diseases of date palm leaves dataset (Madinah, Saudi Arabia)

- **url:** https://data.mendeley.com/datasets/g684ghfxvg/2
- **publisher:** Namoun et al. (Islamic University of Madinah)
- **contents:** Date palm leaf images with 8 types of diseases and infections collected from 10 farms in Madinah. (Project-AgML/date_palm_leaf_disease_classification on HF has 3,089 images, 9 classes incl. black scorch, Fusarium wilt, leaf spots, Mg/Mn/K deficiency, Parlatoria blanchardi, rachis blight - CC BY 4.0.)
- **size:** Count not stated on Mendeley page; HF version 3,089 images
- **format:** Images
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - date palms are minor in Syria (Palmyra/Deir ez-Zor)
- **quality notes:** Middle East field images.
- **ml use:** Date palm disease classifier for eastern Syria users.
- **source page:** https://data.mendeley.com/datasets/g684ghfxvg/2 ; https://huggingface.co/api/datasets/Project-AgML/date_palm_leaf_disease_classification
- **found in batch:** 1 core hubs

### Wheat Leaf Dataset - stripe rust & Septoria (Holeta, Ethiopia)

- **url:** https://data.mendeley.com/datasets/wgd66f8n6h/1
- **publisher:** Hawi Getachew (Admas University)
- **contents:** 407 wheat leaf images: 208 stripe (yellow) rust, 97 Septoria, 102 healthy.
- **size:** 407 images
- **format:** Images (Canon EOS 5D)
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - yellow rust and Septoria are major wheat diseases in Syria
- **quality notes:** Small; single farm.
- **ml use:** Fine-tune/evaluate wheat disease recognition.
- **source page:** https://data.mendeley.com/datasets/wgd66f8n6h/1
- **found in batch:** 1 core hubs

### Wheat disease images - realistic field conditions (John Innes Centre, small set)

- **url:** https://zenodo.org/records/7573133
- **publisher:** Long, Hartley, Morris, Brown (John Innes Centre)
- **contents:** 999-image subset (full set 19,172) of wheat leaves: yellow rust, brown rust, septoria, mildew, healthy.
- **size:** 999 images; 1.0 GB
- **format:** ZIP of images
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - same wheat diseases as Syria (UK imagery)
- **quality notes:** Realistic backgrounds; full 19K set referenced.
- **ml use:** Wheat rust/septoria classifier training/eval.
- **source page:** https://zenodo.org/records/7573133
- **found in batch:** 1 core hubs

### Pistachio Image Dataset (Kirmizi and Siirt)

- **url:** https://data.mendeley.com/datasets/h7pf57cgg9
- **publisher:** Selçuk University (Mendeley Data)
- **contents:** 2,148 images of pistachio nuts (1,232 Kirmizi, 916 Siirt) + 16 morphological features.
- **size:** 2,148 images
- **format:** Images + tabular features
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** Medium – varieties grown in Syria; variety/quality sorting, not disease.
- **quality notes:** Lab images; classification benchmark (~98.8% VGG16).
- **ml use:** Nut variety/quality classifier; transfer learning.
- **source page:** https://data.mendeley.com/datasets/h7pf57cgg9
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### White Cabbage Leaf Damage Dataset (Bilecik, Türkiye)

- **url:** https://data.mendeley.com/datasets/v4f4mxpy32
- **publisher:** Mendeley Data (Turkish contributors)
- **contents:** 3,961 field JPEGs with YOLO labels; 86,270 boxes (cabbage, head, damaged) for pest/disease damage.
- **size:** 3,961 images
- **format:** JPEG + YOLO TXT
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** Medium – cabbage grown in Syria; field conditions Mediterranean.
- **quality notes:** Damage class generic (not pest-specific).
- **ml use:** Object detection pretraining for field crop damage.
- **source page:** https://data.mendeley.com/datasets/v4f4mxpy32
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Sunn-pest-damaged and healthy wheat grains dataset (six Turkish cultivars)

- **url:** https://doi.org/10.17632/gmw48bvxdz.1
- **publisher:** Middle East Technical University (Mendeley Data)
- **contents:** 170 images (83 damaged, 87 healthy) containing 3,565 wheat grains of Bezostaja, Müfitbey, Nacibey, Sönmez-2001, Tosunbey, Ekiz.
- **size:** 170 images / 3,565 grains
- **format:** Images
- **license:** Not stated on record page (check repository)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – Sunn pest (السونة) is a key Syrian wheat pest; Bezostaja-type wheats known in region.
- **quality notes:** Small.
- **ml use:** Grain damage classifier; data augmentation seed.
- **source page:** https://avesis.metu.edu.tr/yayin/eaf349ff-ea7a-4ec2-b2a3-ebeb4565c4f0/sunn-pest-damaged-and-healthy-wheat-grains-dataset-across-different-cultivars
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Jordan22 plant disease image dataset

- **url:** https://github.com/shahd1995913/Jordan22_Dataset
- **publisher:** Yarmouk University (Jordan)
- **contents:** 2,310 RGB field images (1,278 diseased, 1,032 healthy) of cucumber, tomato, lettuce, cabbage; 8 classes; farms in Ramtha, Mafraq, Mansheya.
- **size:** 2,310 images (abstract says 3,210 – inconsistent)
- **format:** Images on Google Drive
- **license:** README: 'All rights reserved' (article CC BY 3.0)
- **commercial reuse:** no
- **redistribution:** no
- **syria relevance:** High – same vegetable systems and conditions as Daraa/southern Syria.
- **quality notes:** Coarse healthy/diseased labels per crop.
- **ml use:** Fine-tuning/eval for Levant vegetable disease detection (with permission).
- **source page:** https://www.mdpi.com/2079-9292/13/24/4942/htm
- **found in batch:** 3 Lebanon Jordan Turkey and regional

## remote_sensing_landcover (32)

### FAO GIEWS Earth Observation indicators for Syria (ASI, VHI, NDVI anomaly, VCI, precipitation)

- **url:** https://www.fao.org/giews/earthobservation/country/index.jsp?code=SYR
- **publisher:** FAO GIEWS
- **contents:** Agricultural Stress Index, Drought Intensity, Weighted Mean VHI (seasonal), NDVI anomaly, VCI, VHI, estimated precipitation/anomaly; cropland & grassland masks; Season 1/2 views; national and sub-national aggregated time series.
- **size:** Latest 36 months in maps/graphs; dekadal/monthly/annual series (start year not stated)
- **format:** CSV (spatially aggregated national/sub-national time series), WMS/WMTS raster, ArcGIS Online
- **license:** FAO statistical database terms (CC BY 4.0 unless stated) - not stated on page itself
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Syria-specific drought and vegetation stress monitoring at sub-national level
- **quality notes:** Coarse (~1 km VHI basis) but consistent; good for seasonal drought context rather than field level.
- **ml use:** Features for drought-stress answers ('is my governorate in drought this dekad?'); ground truth for evaluating seasonal advisory responses; tool/API for a live agent.
- **source page:** https://www.fao.org/giews/earthobservation/country/index.jsp?code=SYR
- **found in batch:** 1 core hubs

### Syrian Arab Republic: NDVI at Subnational Level (HDX, WFP/NASA)

- **url:** https://response.reliefweb.int/whole-syria/data?page=0
- **publisher:** WFP & NASA
- **contents:** Dekadal NDVI vegetation indicators aggregated to Syrian sub-national units.
- **size:** Not stated
- **format:** Not stated (HDX CSV typical - not verified)
- **license:** Not shown
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Syria-specific crop/vegetation monitoring time series
- **quality notes:** Listing only (HDX unreachable); dated 15 Sep 2024 on listing. [Also described in batch 2 HDX and remote sensing: 250 m-1 km MODIS basis - seasonal signal only, not field level. Posted 15 Sep 2024 in listing.]
- **ml use:** Features for seasonal vegetation-condition answers by governorate/district; correlate with yields.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=0
- **found in batch:** 1 core hubs

### World Bank EO4SD Syria agriculture layers (Cultivated area 2010-2016, Crop growth 2015, Cultivation trend)

- **url:** https://datacatalog.worldbank.org/search/dataset/0037811/syria-cultivated-area
- **publisher:** World Bank Group / ESA (Earth Observation for Sustainable Development)
- **contents:** Earth-observation derived rasters for Syria: cultivated area (2010-2016), crop growth (2015, 245.1 KB TIFF), cultivated area trend (221 KB TIFF); EO4SD Agriculture Portal.
- **size:** ~0.2-0.25 MB per TIFF
- **format:** GeoTIFF, HTML listing
- **license:** CC BY-NC 4.0
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** high - Syria-specific cultivated-area maps spanning conflict years
- **quality notes:** Small coarse rasters; sparse documentation (descriptions truncated).
- **ml use:** Cropland masks/context; training features for crop-extent reasoning.
- **source page:** https://datacatalog.worldbank.org/search/dataset/0037811/syria-cultivated-area ; https://datacatalog.worldbank.org/search/dataset/0037810/syria-crop-growth ; https://datacatalog.worldbank.org/search/dataset/0037808/syria-cultivation-trend
- **found in batch:** 1 core hubs

### Land use/land cover in Iraq and Syria, 2000-2016 (Eklund, Brandt, Prishchepov)

- **url:** https://zenodo.org/record/4224926
- **publisher:** Lund University / University of Copenhagen
- **contents:** Annual maps of single- and double-cropped cropland, bare soil and other non-cropland vegetation; yearly classification, cropland extent, fallow maps for Syria, summary maps.
- **size:** 20.3 MB (RAR)
- **format:** RAR archive of rasters
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - Syria-specific annual cropland/fallow dynamics through conflict years
- **quality notes:** Newer version exists on Zenodo; internal format not stated.
- **ml use:** Cropland/fallow context; training labels for crop-extent models; evaluation of land-abandonment answers.
- **source page:** https://zenodo.org/record/4224926
- **found in batch:** 1 core hubs

### ECO-Syria 10 m land-cover map and Syria Land Cover Mapathon training points (Lund University)

- **url:** https://landscapedetectives.blogg.lu.se/2026/01/15/unveiling-syrias-landcover-through-participatory-mapping-approach/
- **publisher:** Lund University (Landscape Detectives / ECO-Syria)
- **contents:** Publicly accessible 10 m Syria land-cover map (14 target classes incl. refugee camp areas, abandoned farmland); ~1,600 citizen-science labelled training/validation points (to be released on Zenodo).
- **size:** ~1,600 labelled points; map size not stated
- **format:** Map viewer; training data planned on Zenodo
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Syria-specific, includes abandoned farmland class
- **quality notes:** Training data not yet released at time of page; license unknown.
- **ml use:** Land-cover context; labels for fine-tuning crop/abandonment classifiers.
- **source page:** https://landscapedetectives.blogg.lu.se/2026/01/15/unveiling-syrias-landcover-through-participatory-mapping-approach/
- **found in batch:** 1 core hubs

### ESA WorldCereal 10 m 2021 v100 (temporary crops, winter/spring cereals, maize, irrigation)

- **url:** https://zenodo.org/records/7875105
- **publisher:** ESA WorldCereal consortium
- **contents:** Global annual and seasonal crop maps with confidence layers per agro-ecological zone: temporary crops, winter cereals (wheat, barley, rye), spring cereals, maize, active irrigation for main seasons; AEZ GeoJSON; QGIS styles.
- **size:** 236.9 GB total
- **format:** GeoTIFF in ZIP, GeoJSON
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - global product covering Syria; winter cereals are Syria's main crop
- **quality notes:** 2021 only; accuracy in Syria not reported on page; irrigation layer missing in AEZs without thermal Landsat.
- **ml use:** Cereal masks for location-aware answers; weak labels.
- **source page:** https://zenodo.org/records/7875105
- **found in batch:** 1 core hubs

### Global 30 m winter-triticeae crop maps 2017-2022 (Fu et al., ESSD 2025)

- **url:** https://essd.copernicus.org/articles/17/95/2025/essd-17-95-2025.pdf
- **publisher:** Fu et al.; Science Data Bank DOI 10.57760/sciencedb.12361
- **contents:** 30 m binary maps of winter wheat, winter barley, winter rye and triticale for 66 countries, 2017-2022, sample-free method.
- **size:** Not stated
- **format:** GeoTIFF (1 = winter triticeae)
- **license:** Article CC BY 4.0; dataset license not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Syria inclusion not confirmed in main text (see supplement Table S1)
- **quality notes:** Need to verify Syria coverage before use.
- **ml use:** Multi-year winter-cereal extent features.
- **source page:** https://essd.copernicus.org/articles/17/95/2025/essd-17-95-2025.pdf
- **found in batch:** 1 core hubs

### ESA WorldCover 10 m 2021 v200

- **url:** https://zenodo.org/records/7254221
- **publisher:** ESA / VITO
- **contents:** Global 10 m land cover, 11 classes aligned with FAO LCCS (incl. cropland, tree cover, grassland, bare).
- **size:** 124.0 GB
- **format:** ZIP of 60-degree macrotiles (GeoTIFF inside)
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - global base layer covering Syria
- **quality notes:** Single-year snapshot; cropland class does not separate orchards well.
- **ml use:** Base land-cover context for location questions.
- **source page:** https://zenodo.org/records/7254221
- **found in batch:** 1 core hubs

### Copernicus Sentinel-2 MSI Level-2A surface reflectance (Harmonized, GEE COPERNICUS/S2_SR_HARMONIZED)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED
- **publisher:** European Union / ESA / Copernicus (distributed via CDSE and Google Earth Engine)
- **contents:** Multispectral surface reflectance, 12 bands: 10 m (B2,B3,B4,B8), 20 m (red-edge B5-B7,B8A, SWIR B11,B12), 60 m (B1,B9); Scene Classification (SCL) and cloud/snow probability masks. Available 2017-03-28 to present in GEE (L1C from 2015). Revisit 5 days.
- **size:** Petabyte-scale global archive; Syria covered by ~25-30 MGRS tiles (tile count estimate, not from page)
- **format:** Cloud-optimised rasters (JP2/COG via CDSE; GEE ImageCollection)
- **license:** Copernicus Sentinel Data Terms and Conditions: free, full and open access; reproduction, distribution, adaptation allowed with attribution 'Contains modified Copernicus Sentinel data [Year]'
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - the core free imagery for field-level mapping of wheat/barley, olive/pistachio orchards, irrigation and burned forest in Syria; frequent cloud-free passes in the dry season
- **quality notes:** GEE warns 2017-2018 L2 coverage not yet global (use L1C + own correction for early years). Processing-baseline 04.00 DN offset handled in Harmonized collection. Use Cloud Score+ for cloud masking. [commercial_reuse: yes (licence grants use 'in so far as lawful'; commercial use not explicitly excluded)] [redistribution: yes (with attribution)]
- **ml use:** Primary input: build monthly/seasonal composites; compute NDVI/EVI/NBR/red-edge indices; train crop-type and orchard classifiers (Random Forest, U-Net, temporal transformers); detect tree loss via NDVI/NBR time-series breaks (2017->now); dNBR for burn scars (Latakia 2020/2025). Also a source of image patches for a Syria-specific EuroSAT-like benchmark.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S2_SR_HARMONIZED ; https://ads.atmosphere.copernicus.eu/licences/ec-sentinel
- **found in batch:** 2 HDX and remote sensing

### Copernicus Sentinel-1 SAR GRD (GEE COPERNICUS/S1_GRD)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD
- **publisher:** European Union / ESA / Copernicus
- **contents:** C-band SAR backscatter (VV, VH / HH, HV), IW/SM/EW modes, 10 m pixels, terrain-corrected and calibrated (dB). 2014-10-03 to present. Revisit 6 days (per page).
- **size:** Global archive; multi-TB for Syria time series
- **format:** GEE ImageCollection; SAFE/COG via CDSE
- **license:** Copernicus Sentinel Data Terms and Conditions (free, full and open, attribution required)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - cloud-independent; captures winter-crop structure during the rainy season (Dec-Mar) when optical data are cloudy; used by FAO for the 2022 Syria proxy land cover
- **quality notes:** Page does not mention Sentinel-1B loss (Dec 2021) which halved revisit until Sentinel-1C; speckle needs filtering; terrain effects in coastal mountains. [commercial_reuse: yes (see Sentinel licence)] [redistribution: yes (with attribution)]
- **ml use:** Fuse VV/VH time series with Sentinel-2 for crop type and orchard mapping (e.g., Akcay et al. 2023 olive mapping reached 98% OA with S1+S2); detect sudden structure loss (tree felling) as drops in VH backscatter/coherence.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/COPERNICUS_S1_GRD ; https://fscluster.org/turkey_syria_earthquake/document/fao-syrian-arab-republic-rapid
- **found in batch:** 2 HDX and remote sensing

### Copernicus Data Space Ecosystem (CDSE) - free access to Sentinel archive, Sentinel Hub and openEO

- **url:** https://dataspace.copernicus.eu/
- **publisher:** European Commission / ESA (Copernicus)
- **contents:** Full Sentinel-1/2/3/5P archive plus CLMS products, with browser, STAC/OData/S3 download, Sentinel Hub processing APIs and openEO. Free tier for general users: 4 concurrent downloads x 20 MB/s, 12 TB/month; Sentinel Hub 10,000 processing units + 10,000 requests/month; openEO 10,000 credits/month; 50,000 COG HTTP requests/month.
- **size:** Full archive (petabytes)
- **format:** SAFE, JP2, COG, NetCDF; APIs
- **license:** Copernicus Sentinel data licence (free, full, open) + CDSE terms
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - alternative to Google Earth Engine that avoids GEE's non-commercial restrictions for a commercial product
- **quality notes:** Registration required (not done here). Quotas may limit national-scale processing; openEO and Sentinel Hub suited for field-scale pilots. [commercial_reuse: yes (data licence); platform terms not re-read] [redistribution: yes (data, with attribution)]
- **ml use:** Download Sentinel-2 tiles for training-patch extraction; run WorldCereal-style openEO workflows; on-demand NDVI time series for a farmer's field polygon inside the assistant (field-level advisory).
- **source page:** https://documentation.dataspace.copernicus.eu/Quotas.html
- **found in batch:** 2 HDX and remote sensing

### USGS Landsat Collection 2 Level-2 surface reflectance & temperature (Landsat 4-9; GEE LANDSAT/LC09/C02/T1_L2 and siblings)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC09_C02_T1_L2
- **publisher:** USGS / NASA
- **contents:** 30 m surface reflectance (SR_B1-B7) and 100 m thermal resampled to 30 m (ST_B10), QA_PIXEL cloud masks. Landsat 9 from Oct 2021, 16-day revisit per satellite; archive back to 1984 (TM) via sibling collections.
- **size:** Global archive
- **format:** GeoTIFF/COG; GEE ImageCollection
- **license:** Public domain - 'may be used, transferred, or reproduced without copyright restriction'; credit USGS
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - only free source for pre-war (1984-2015) baselines: needed to quantify orchard and forest loss since 2011 (Afrin, Idlib, Latakia) and irrigated area decline
- **quality notes:** 30 m too coarse for individual trees but good for orchard blocks >~1 ha; Landsat 7 SLC-off stripes after 2003; scale factors 0.0000275/-0.2 must be applied.
- **ml use:** Build 1985-now annual composites; LandTrendr/CCDC break detection for orchard/forest clearing dates; train cropland abandonment models (used by Hazaymeh et al. 2022 and Li et al. 2022 for Syria); thermal band supports irrigation detection (as in WorldCereal).
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/LANDSAT_LC09_C02_T1_L2
- **found in batch:** 2 HDX and remote sensing

### Google Dynamic World V1 - near-real-time 10 m land use/land cover

- **url:** https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_DYNAMICWORLD_V1
- **publisher:** Google and World Resources Institute (with National Geographic Society)
- **contents:** Per-Sentinel-2-scene class probabilities for 9 classes (water, trees, grass, flooded vegetation, crops, shrub & scrub, built, bare, snow & ice) plus 'label' band; 10 m; 2015-06-27 to present; produced from S2 L1C scenes with <=35% cloud.
- **size:** Global, one image per S2 scene
- **format:** GEE ImageCollection
- **license:** CC BY 4.0 (contains modified Copernicus Sentinel data)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - gives a dense time series of 'trees' and 'crops' probabilities over Syria, enabling monthly tracking of tree-cover loss and cultivated area
- **quality notes:** Page warns crop probabilities can be low (crops defined by change over time) and arid/bare surfaces get low confidence - relevant to Syrian steppe; threshold top-1 probability. Sparse olive orchards may be labelled crops/shrub rather than trees. [commercial_reuse: yes (CC BY 4.0)] [redistribution: yes (attribution)]
- **ml use:** Weak labels / pre-classification: compute per-year mode or mean 'trees' probability to flag candidate orchard/forest loss pixels, then verify with Sentinel-2 or VHR; seed training samples for a Syria crop-type model; pretrained-label baseline to compare against custom models.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_DYNAMICWORLD_V1
- **found in batch:** 2 HDX and remote sensing

### ESA WorldCover 10 m 2021 v200 (GEE ESA/WorldCover/v200)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200
- **publisher:** ESA WorldCover Consortium
- **contents:** Global 10 m land cover for 2021 with 11 classes incl. tree cover (10), shrubland, grassland, cropland (40), built-up, bare/sparse, permanent water, herbaceous wetland. v100 (2020) also exists.
- **size:** Global (~ hundreds of GB; Syria subset a few hundred MB - estimate)
- **format:** GeoTIFF/COG; GEE ImageCollection
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - consistent 10 m cropland and tree cover masks for Syria for 2020 and 2021
- **quality notes:** Accuracy documented in external validation report (not on GEE page). Orchards may be split between tree cover and cropland classes. [redistribution: yes (attribution)]
- **ml use:** Static mask for sampling: restrict crop-type labelling to class 40, orchard/forest loss detection to class 10; stratification for validation samples; baseline to evaluate Syria-specific maps (ECO-Syria).
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCover_v200
- **found in batch:** 2 HDX and remote sensing

### ESA WorldCereal 10 m 2021 v100 on Google Earth Engine (ESA/WorldCereal/2021/MODELS/v100)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCereal_2021_MODELS_v100
- **publisher:** ESA WorldCereal Consortium
- **contents:** 10 m global products per agro-ecological zone: temporary crops, winter cereals, spring cereals, maize, active irrigation; bands 'classification' (0/100) and 'confidence' (0-100); 2021 season (availability listed 2020-01-01 to 2021-12-31).
- **size:** Up to 106 AEZ images per product
- **format:** GEE ImageCollection (also COG on Zenodo)
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - winter cereals layer is essentially Syria's wheat+barley area for 2021 (a drought year); irrigation layer highlights Euphrates/Khabur/Orontes schemes
- **quality notes:** Each AEZ processed independently; no accuracy numbers on the page (see Van Tricht et al. 2023 ESSD preprint). Single year only; WorldCereal system can be rerun via openEO for other seasons. [redistribution: yes (attribution)]
- **ml use:** Ready-made wheat/barley mask to compare with Syrian MoAAR area statistics; pseudo-labels for training a multi-year Syria cereal map; irrigated/rainfed distinction for advisory (irrigation scheduling vs drought coping).
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/ESA_WorldCereal_2021_MODELS_v100
- **found in batch:** 2 HDX and remote sensing

### MODIS MOD13Q1 v6.1 Terra Vegetation Indices 16-day 250 m

- **url:** https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MOD13Q1
- **publisher:** NASA LP DAAC / USGS EROS
- **contents:** NDVI, EVI, surface reflectance (red, NIR, blue, MIR), QA and view geometry; 250 m; 16-day composites; Feb 2000-present.
- **size:** Global
- **format:** GEE ImageCollection; HDF-EOS
- **license:** No restrictions on use, sale or redistribution (LP DAAC)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - 25-year vegetation record covering the 2008-09 drought and conflict years; used in Li et al. 2022 Syria cropland study
- **quality notes:** 250 m: field-level detail lost in small-holder NW Syria; good for large rainfed plains of Hasakeh/Raqqa.
- **ml use:** Seasonal phenology features (start/peak of season) for crop-type and abandonment models; drought anomaly context in assistant answers.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/MODIS_061_MOD13Q1
- **found in batch:** 2 HDX and remote sensing

### GLAD Global cropland extent and change 2003-2019 (Potapov et al. 2021, Nature Food)

- **url:** https://glad.umd.edu/dataset/croplands
- **publisher:** University of Maryland GLAD lab
- **contents:** 30 m Landsat-based cropland masks for four-year intervals ending 2003, 2007, 2011, 2015, 2019 (annual and perennial herbaceous crops; perennial woody crops excluded; fallow <=4 yrs) plus ~3 km percent-cropland overviews and net-change 2003-2019 layers. Also GEE assets users/potapovpeter/Global_cropland_[year].
- **size:** Global quadrant GeoTIFFs (size unclear)
- **format:** 8-bit LZW GeoTIFF (WGS84); GEE ImageCollections
- **license:** not stated on dataset page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - brackets the war (2011 vs 2015 vs 2019) for Syrian cropland extent change; note woody crops (olives) are excluded by definition
- **quality notes:** 4-year composites blur single-season abandonment; excludes orchards - complementary to tree-loss products.
- **ml use:** Pre/post-2011 cropland change labels for abandonment modelling; negative sample for orchards (perennial woody crops excluded) when building an orchard classifier.
- **source page:** https://glad.umd.edu/dataset/croplands
- **found in batch:** 2 HDX and remote sensing

### GFSAD30 cropland extent 2015 - Europe, Central Asia, Russia and Middle East (GFSAD30EUCEARUMECE) + GFSAD30VAL validation samples

- **url:** https://www.earthdata.nasa.gov/data/catalog/lpcloud-gfsad30eucearumece-001
- **publisher:** USGS / NASA MEaSUREs (LP DAAC)
- **contents:** 30 m Landsat-derived cropland/non-cropland map for nominal 2015 covering Europe, Central Asia, Russia and the Middle East; companion GFSAD30VAL shapefiles of independent cropland/non-cropland validation samples (3x3-pixel clusters) in 7 global regions.
- **size:** unclear
- **format:** GeoTIFF; validation as Shapefile
- **license:** EOSDIS Data Use and Citation Guidance - 'openly shared, without restriction'
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - mid-conflict (2015) 30 m cropland map for Syria; Syria inclusion inferred from 'Middle East' coverage, not named on page
- **quality notes:** Accuracy/limitations in ATBD p.20 (not read). Single year. [commercial_reuse: yes (open NASA data, citation requested)]
- **ml use:** Independent cropland reference for 2015; validation points can be reused to test Syria cropland models.
- **source page:** https://www.earthdata.nasa.gov/data/catalog/lpcloud-gfsad30eucearumece-001 ; https://www.earthdata.nasa.gov/data/catalog/lpcloud-gfsad30val-001
- **found in batch:** 2 HDX and remote sensing

### Syria annual 30 m productive cropland maps and 1 km night-time-light maps (Li et al. 2022, Nature Food 'Civil war hinders crop production and threatens food security in Syria')

- **url:** https://link.springer.com/10.1038/s43016-021-00432-4
- **publisher:** Li X.-Y., Li X., Fan Z. et al. (Wuhan University); data on Zenodo record 5706374
- **contents:** Annual productive-cropland maps for all of Syria at 30 m (Landsat, Random Forest in GEE) covering pre-war and 2012-2019, plus 1 km NTL maps as war-intensity proxy; PERSIANN-CDR rainfall; figure source data; code on GitHub (whulixiya/Civil-war-hinders-crop-production-and-threatens-food-security-in-Syria).
- **size:** unclear
- **format:** GeoTIFF (Zenodo) + figure source data; code
- **license:** not stated in the text read
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - the only published nationwide annual Syria cropland time series through the war
- **quality notes:** Zenodo and GitHub could not be opened from this sandbox. 'Productive cropland' definition is specific to the paper.
- **ml use:** Multi-year labels/pseudo-labels for training Sentinel-2 cropland models for Syria; evaluation of assistant answers on where farming expanded/declined; reviewers can cite it.
- **source page:** https://link.springer.com/10.1038/s43016-021-00432-4
- **found in batch:** 2 HDX and remote sensing

### Agricultural land abandonment in the Syrian Yarmouk basin from Landsat NDVI/NDMI (Hazaymeh et al. 2022, Sensors)

- **url:** https://pmc.ncbi.nlm.nih.gov/articles/PMC9146992
- **publisher:** Hazaymeh, Sahwan, Al Shogoor, Schuett (Sensors 22(10):3931)
- **contents:** ~1,650 Landsat-5/8 scenes (1986-2021) in GEE; NDVI/NDMI phenology comparison for Dara'a, Quneitra, As-Sweida, Rural Damascus; 111 Syrian + 39 Jordanian digitised sample points; checked against MoAAR statistics, rainfall and OCHA return data (903,370 returnees).
- **size:** Article
- **format:** Article; data on request
- **license:** Article CC BY 4.0; data available on request from first author
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - southern Syria abandonment and recultivation
- **quality notes:** Small sample; 2011-2012 missing; phase boundaries inconsistent in text. [commercial_reuse: yes (article text/figures CC BY)] [redistribution: yes (article)]
- **ml use:** Phenology-based abandonment method and sample design reusable with Sentinel-2; ground-truth facts for reviewers.
- **source page:** https://pmc.ncbi.nlm.nih.gov/articles/PMC9146992
- **found in batch:** 2 HDX and remote sensing

### Monitoring LULC change in Syria 2010-2018 with multitemporal Landsat (Mohamed, Anders & Schneider 2020, Land)

- **url:** https://mdpi.com/2073-445X/9/7/226
- **publisher:** Humboldt University of Berlin authors; MDPI Land 9(7):226
- **contents:** National 6-class Landsat maps (rangeland, cultivated, bare, forest/wooded, urban, water) for 2010/2014/2018, OA 86.4% with 1,012 validation points; area-adjusted estimates (cultivated ~4.78 Mha in 2010, -1.02 Mha by 2014). Notes orchards confused with forest and cites >51.7 kha tree crops cleared 2010-2017 (official statistics).
- **size:** Article
- **format:** Article
- **license:** CC BY 3.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - nationwide conflict-era land cover change
- **quality notes:** Maximum likelihood classifier; forest 'increase' attributed by authors to misclassification of tree crops - a warning for orchard mapping.
- **ml use:** Highlights the orchard-vs-forest confusion a Syria tree model must solve (needs phenology + texture/VHR); area figures for reviewer checks.
- **source page:** https://mdpi.com/2073-445X/9/7/226
- **found in batch:** 2 HDX and remote sensing

### Cropland abandonment in northeast Syria: drought, economic restructuring and migration (Environmental Research Letters, Jan 2024)

- **url:** https://doaj.org/article/6413a86e9fb540749c0a85deb1d92e02
- **publisher:** Environmental Research Letters (IOP; open access, authors not captured - Lund University affiliation per search)
- **contents:** Satellite land-use classification of NE Syria combined with surveys/interviews of migrant farmers in Turkey; high abandonment 2001-2013, sharp drop in cultivation 2008-2009; attributes pre-2011 abandonment to water mismanagement and political economy.
- **size:** Article
- **format:** Article
- **license:** unclear on page read (ERL is OA)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - NE Syria breadbasket
- **quality notes:** Sensor and figures not in abstract.
- **ml use:** Context and narratives for the assistant on why fields were abandoned; reviewer reference.
- **source page:** https://doaj.org/article/6413a86e9fb540749c0a85deb1d92e02
- **found in batch:** 2 HDX and remote sensing

### Google / DeepMind AlphaEarth Foundations Satellite Embedding V1 (annual, 10 m, 2017-2024)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL
- **publisher:** Google and Google DeepMind
- **contents:** Annual 64-dimensional unit-length embedding per 10 m pixel (bands A00-A63), learned from Sentinel-1, Sentinel-2, Landsat and other EO inputs; 2017-2024; tiles ~164 km.
- **size:** Global annual layers
- **format:** GEE ImageCollection GOOGLE/SATELLITE_EMBEDDING/V1/ANNUAL
- **license:** CC BY 4.0 - attribution 'The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind.'
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - lets a small team map Syrian crops/orchards with few labels; year-to-year embedding change flags lost orchards/forest
- **quality notes:** Intended uses per page: clustering, classification, regression, change detection (dot product between years). Model is a black box; validate locally. [commercial_reuse: yes (CC BY 4.0)] [redistribution: yes (attribution)]
- **ml use:** Few-shot classifier: a few hundred labelled Syrian points (wheat, barley, olive, pistachio, forest, fallow) -> Random Forest/kNN on embeddings; change detection 2017->2024 to locate tree loss; fast prototype before training custom Sentinel-2 models.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL
- **found in batch:** 2 HDX and remote sensing

### Fields of The World (FTW) benchmark + FTW Global Field Boundary Map v1.1 (2024-2025)

- **url:** https://arxiv.org/html/2409.16252v2
- **publisher:** Kerner Lab (ASU), Microsoft and partners
- **contents:** Benchmark: ~70,462 Sentinel-2 chips (256x256, 10 m RGB+NIR, two dates) with 1.63 M field polygons from 24 countries (Europe, Kenya, Rwanda, South Africa, Cambodia, India, Vietnam, Brazil) - no Middle East. Global Map v1.1: 10 m field boundaries for 241 countries/territories (2024, 2025) predicted by a U-Net/EfficientNet-B7 trained on the CC-BY subset; paper states the Middle East is absent from training so predictions there are unvalidated.
- **size:** Benchmark: 70k chips; global map: global rasters/vectors
- **format:** fiboa GeoParquet polygons, raster masks; global map on source.coop/ftw/global-data
- **license:** Benchmark: per-country source licences; Global Map: CC BY
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - provides a first-cut Syrian field boundary layer (unvalidated) and a pretrained model to fine-tune on Syrian fields
- **quality notes:** Over-fragmentation of smallholder fields noted; Syrian accuracy unknown - must be checked against VHR or ECO-Syria points. [commercial_reuse: yes for global map (CC BY); benchmark varies by country] [redistribution: yes (global map, attribution)]
- **ml use:** Delineate Syrian field parcels (needed to aggregate pixel crop predictions to fields and to let farmers pick 'my field' in the app); fine-tune FTW baseline with a few hundred Syrian field polygons (Lebanon wheat study did exactly this).
- **source page:** https://arxiv.org/html/2409.16252v2 ; https://www.microsoft.com/en-us/research/wp-content/uploads/2026/04/FTW_Global_Map_v1.1.pdf
- **found in batch:** 2 HDX and remote sensing

### CropHarvest - global crop/non-crop and crop-type labels with S1/S2/ERA5/DEM inputs (NASA Harvest)

- **url:** https://github.com/nasaharvest/cropharvest
- **publisher:** NASA Harvest (Univ. of Maryland and partners)
- **contents:** 95,186 labelled points from 21 datasets (33,205 multiclass crop-type), 74% paired with Sentinel-2, Sentinel-1, SRTM and ERA5 monthly time series; benchmarks and pretrained models.
- **size:** unclear (Zenodo records 7257688, 5828893)
- **format:** HDF5/GeoJSON via Python package
- **license:** CC BY-SA 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low-medium - Middle East coverage not confirmed on page; useful for pretraining crop/non-crop models transferable to Syria
- **quality notes:** Zenodo blocked here; country list not checked. [commercial_reuse: yes (share-alike)] [redistribution: yes (CC BY-SA)]
- **ml use:** Pretrain a pixel time-series crop classifier, then fine-tune with Syrian samples (ECO-Syria mapathon points, WorldCereal pseudo-labels).
- **source page:** https://github.com/nasaharvest/cropharvest
- **found in batch:** 2 HDX and remote sensing

### EuroSAT Sentinel-2 land use benchmark (27,000 patches) - Europe only

- **url:** https://github.com/phelber/eurosat
- **publisher:** Helber et al. (DFKI)
- **contents:** 27,000 labelled 64x64 Sentinel-2 patches, 13 bands (and RGB version), 10 classes incl. AnnualCrop, PermanentCrop (orchards/olives), Pasture, Forest, HerbaceousVegetation; from cities in 34 European countries.
- **size:** ~27,000 patches (~2 GB multispectral - size not on page)
- **format:** GeoTIFF/JPEG patches
- **license:** not named in paper (paper says Sentinel-2 source can be used commercially); check repo
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low - European only, but PermanentCrop vs AnnualCrop classes are directly analogous to Syrian olive vs wheat land
- **quality notes:** No Middle East samples; domain shift to arid Syria.
- **ml use:** Pretraining/transfer for a patch classifier; template for building a 'SyriaSAT' benchmark with the same 10-class scheme from Sentinel-2 + ECO-Syria/WorldCover labels.
- **source page:** https://arxiv.org/pdf/1709.00029
- **found in batch:** 2 HDX and remote sensing

### BigEarthNet v2.0 (reBEN) Sentinel-1/2 multi-label benchmark - Europe only

- **url:** https://arxiv.org/abs/2407.03653
- **publisher:** TU Berlin (BigEarth)
- **contents:** 549,488 paired Sentinel-1/Sentinel-2 patches (1.2 x 1.2 km) with pixel-level reference maps and scene multi-labels from CORINE Land Cover 2018 (19 classes incl. permanent crops, olive groves in CLC nomenclature).
- **size:** 549,488 patch pairs (size not on page)
- **format:** GeoTIFF/Parquet via bigearth.net
- **license:** not stated on abstract page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low - European countries only (no Middle East); still useful for pretraining S1+S2 encoders
- **quality notes:** CORINE labels are 2018 and coarse (25 ha MMU).
- **ml use:** Pretrain multi-modal encoders; not usable as Syrian labels.
- **source page:** https://arxiv.org/abs/2407.03653
- **found in batch:** 2 HDX and remote sensing

### SSL4EO-S12 - global unlabelled Sentinel-1/2 dataset for self-supervised pretraining

- **url:** https://github.com/zhu-xlab/SSL4EO-S12
- **publisher:** Technical University of Munich (Zhu lab)
- **contents:** 251,079 globally distributed locations (Gaussian around the 10,000 most-populated cities) x 4 seasons (2021) x Sentinel-1 GRD, Sentinel-2 L1C and L2A; ~3.7 TB uncompressed (JPEG version <50 GB per product); pretrained models.
- **size:** ~3.7 TB raw; ~450-500 GB compressed per product
- **format:** GeoTIFF / JPEG
- **license:** Source imagery under Copernicus terms; dataset licence not stated on page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - global city-based sampling should include Damascus, Aleppo, Homs etc. surroundings (farmland), i.e. Syrian terrain seen in pretraining (inferred, not verified)
- **quality notes:** Urban-biased sampling; no labels.
- **ml use:** Use its pretrained ResNet/ViT weights as a starting point for Syria crop/orchard segmentation with few labels.
- **source page:** https://ar5iv.labs.arxiv.org/html/2211.07044
- **found in batch:** 2 HDX and remote sensing

### FAO Rapid Geospatial Assessment after the 2023 earthquake in Syria (Sentinel-1 2022 proxy land cover, irrigated cropland exposure)

- **url:** https://fscluster.org/turkey_syria_earthquake/document/fao-syrian-arab-republic-rapid
- **publisher:** FAO (via Food Security Cluster)
- **contents:** 10 m 2022 proxy land cover from Sentinel-1 (legend from AIT/ICARDA/WASWC 2004), EOS damage proxy, WorldPop; results on sub-districts and 10 km2 hexagons: ~110 km2 built-up damaged; most exposed irrigated cropland in Afrin, Ain Al Arab, A'zaz, As-Salamiyeh, Al Ma'ra; exposed wells, waterways and dams listed.
- **size:** PDF report
- **format:** PDF (attachments)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - national 10 m Syria land cover (2022) built by FAO with a Syria-specific ICARDA legend
- **quality notes:** No dataset download given; report chose HDX boundaries as most detailed.
- **ml use:** Evidence that Sentinel-1 alone can map Syrian land cover; legend (ICARDA) is a good target class scheme for the Syria crop map; earthquake-impact facts for assistant answers.
- **source page:** https://fscluster.org/turkey_syria_earthquake/document/fao-syrian-arab-republic-rapid
- **found in batch:** 2 HDX and remote sensing

### Esri / Impact Observatory 10 m Annual Land Use Land Cover 2017-2025 (GEE community catalog)

- **url:** https://gee-community-catalog.org/projects/S2TSLULC/
- **publisher:** Impact Observatory for Esri (GEE curation by Samapriya Roy)
- **contents:** Annual 9-class 10 m Sentinel-2 maps (water, trees, flooded vegetation, crops, built, bare, snow/ice, clouds, rangeland), 2017-2025; assessed average accuracy >75%.
- **size:** Global annual mosaics
- **format:** COG; GEE ImageCollection projects/sat-io/open-datasets/landcover/ESRI_Global-LULC_10m_TS
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - annual 'trees' and 'crops' classes across Syria since 2017 allow simple year-on-year tree-loss and cropland-change maps
- **quality notes:** Annual classification noise can create false change; use multi-year persistence rules. [redistribution: yes (attribution)]
- **ml use:** Cheap first-pass tree-loss map (trees in year t -> non-trees in t+1 persisting 2 yrs) to pick candidate sites; pseudo-labels for training; cross-check with Dynamic World and Hansen.
- **source page:** https://gee-community-catalog.org/projects/S2TSLULC/
- **found in batch:** 2 HDX and remote sensing

### Cloud Score+ for Sentinel-2 (GEE GOOGLE/CLOUD_SCORE_PLUS/V1/S2_HARMONIZED)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_CLOUD_SCORE_PLUS_V1_S2_HARMONIZED
- **publisher:** Google
- **contents:** Per-pixel 10 m clear-sky quality scores (cs, cs_cdf, 0-1) for every Sentinel-2 scene, 2015-present; recommended threshold 0.50-0.65.
- **size:** One image per S2 scene
- **format:** GEE ImageCollection
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - winter-season cloud removal is the main obstacle to mapping Syrian wheat/barley from optical data
- **quality notes:** Backfill still in progress per page.
- **ml use:** Preprocessing step for all Sentinel-2 composites and for filtering training patches.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_CLOUD_SCORE_PLUS_V1_S2_HARMONIZED
- **found in batch:** 2 HDX and remote sensing

### A Decade of Wheat Mapping for Lebanon (2016-2024) - TSViT + FTW field boundaries (geogroup.ai)

- **url:** https://arxiv.org/html/2504.11366v4
- **publisher:** Wehbi, Nasrallah, Zahweh, Takach, Yalla, Ghandour (CNRS Lebanon / partners)
- **contents:** Sentinel-2 multi-temporal wheat mapping in Lebanon 2016-2024 with TSViT + parameter-efficient fine-tuning, trained on in-house labels 2016-2019; field delineation by fine-tuned FTW baseline (best IoU 0.62, F1 0.77 with gradual thresholding); maps viewable at geogroup.ai.
- **size:** Article + web maps
- **format:** Article; maps online
- **license:** arXiv page CC BY-NC-ND 4.0; maps/labels licence not stated
- **commercial reuse:** no
- **redistribution:** unclear
- **syria relevance:** medium-high - same climate, crops and Sentinel-2 tiles as western Syria (Homs/Qusayr plain borders Bekaa); transferable pipeline
- **quality notes:** Labels not released. [commercial_reuse: no (article NC-ND); maps unclear]
- **ml use:** Reference architecture (TSViT on S2 time series + FTW fields) for a Syrian wheat map; potential collaboration/benchmark.
- **source page:** https://arxiv.org/html/2504.11366v4
- **found in batch:** 2 HDX and remote sensing

## soil (3)

### Land use dataset for the Jazira region of Syria (University of Edinburgh)

- **url:** https://www.data.gov.uk/dataset/land-use-dataset-for-the-jazira-region-of-syria
- **publisher:** University of Edinburgh
- **contents:** Land use type, other/tertiary land uses, soil type, secondary soil type and soil code for the Jazira (NE Syria), part of 13 datasets comparing ancient settlement with modern environment.
- **size:** Not stated
- **format:** Not stated (metadata XML/HTML only)
- **license:** No licence other than citation request; no access constraints
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - NE Syria land use & soil types (dated, 2001)
- **quality notes:** Page says 'There are no links to this data' - must request from contact.
- **ml use:** Soil/land-use context for Hasakeh region.
- **source page:** https://www.data.gov.uk/dataset/land-use-dataset-for-the-jazira-region-of-syria
- **found in batch:** 1 core hubs

### SoilGrids 250 m (ISRIC)

- **url:** https://isric.org/explore/soilgrids
- **publisher:** ISRIC - World Soil Information
- **contents:** Global predictions of soil pH, SOC content/density/stock, bulk density, coarse fragments, sand, silt, clay, CEC, total nitrogen at six standard depths.
- **size:** Global (size not stated)
- **format:** Maps via soilgrids.org (REST API paused)
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - global, covers Syria
- **quality notes:** Model predictions with uncertainty; REST API temporarily paused.
- **ml use:** Soil properties lookup by location for fertiliser/crop suitability answers.
- **source page:** https://isric.org/explore/soilgrids
- **found in batch:** 1 core hubs

### Harmonized World Soil Database v2.0 (FAO/IIASA)

- **url:** https://www.fao.org/soils-portal/data-hub/soil-maps-and-databases/harmonized-world-soil-database-v20/en/
- **publisher:** FAO & IIASA
- **contents:** 1 km global soil map linked to attribute DB: 7 layers to 200 cm, USDA texture, bulk density, rootable depth, AWC, effective CEC, total N, C/N, Al saturation.
- **size:** Not stated
- **format:** GIS raster + MS Access (.mdb)
- **license:** Not stated on page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - global, covers Syria
- **quality notes:** Coarse 1 km; license to verify in technical report.
- **ml use:** Soil texture/AWC lookup for irrigation and crop suitability advice.
- **source page:** https://www.fao.org/soils-portal/data-hub/soil-maps-and-databases/harmonized-world-soil-database-v20/en/
- **found in batch:** 1 core hubs

## text_qa_nlp (20)

### AGROVOC multilingual agricultural thesaurus (incl. Arabic)

- **url:** https://aims.fao.org/standards/agrovoc/access-agrovoc
- **publisher:** FAO
- **contents:** SKOS thesaurus of agricultural concepts with labels in FAO languages incl. Arabic; CORE (RDF, NT) and LOD (NT, NQ) downloads; public SPARQL endpoint; SKOSMOS API.
- **size:** Concept count not stated on page
- **format:** RDF, NT, NQ; SPARQL
- **license:** CC BY IGO 3.0 for EN/RU/FR/ES/AR/ZH content
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - Arabic agricultural terminology backbone (not Syria-specific)
- **quality notes:** Authoritative; Arabic coverage extent not stated on page.
- **ml use:** Terminology normalisation, synonym expansion for Arabic retrieval, glossary for translation QA, entity linking.
- **source page:** https://aims.fao.org/standards/agrovoc/access-agrovoc
- **found in batch:** 1 core hubs

### Agriculture QA English-Arabic Pairs (abdulhamed/agriculture_qa_en_ar_pairs)

- **url:** https://huggingface.co/datasets/abdulhamed/agriculture_qa_en_ar_pairs
- **publisher:** Abdulhamed Eid (Hugging Face)
- **contents:** 22,615 agriculture Q&A pairs: original English (from KisanVaani) plus Arabic translations (quickmt-en-ar, context-aware batching); built for SLMs for Egyptian farmers.
- **size:** 22,615 rows; 12.4 MB
- **format:** Parquet
- **license:** Apache-2.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - Arabic agricultural QA, but content is India/Uganda-centric
- **quality notes:** Machine-translated Arabic; preview shows literal errors (e.g. 'variety' rendered مجموعة متنوعة); Uganda/India-specific facts.
- **ml use:** Warm-start Arabic QA fine-tuning; needs filtering/localisation; not suitable as Syria evaluation set.
- **source page:** https://huggingface.co/datasets/abdulhamed/agriculture_qa_en_ar_pairs
- **found in batch:** 1 core hubs

### KisanVaani agriculture-qa-english-only

- **url:** https://huggingface.co/datasets/KisanVaani/agriculture-qa-english-only
- **publisher:** KisanVaani (Hugging Face)
- **contents:** 22.6K English agriculture Q&A pairs on crop production, animal husbandry, soil management, farming practices.
- **size:** 22.6K rows; 2.0 MB parquet
- **format:** Parquet (question, answers)
- **license:** Apache-2.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - English, South Asia/East Africa focus; translatable
- **quality notes:** Short answers, variable quality; already translated to Arabic in entry above.
- **ml use:** Source for translation/adaptation; format template for Syrian QA set.
- **source page:** https://huggingface.co/api/datasets/KisanVaani/agriculture-qa-english-only (via HF API/MCP)
- **found in batch:** 1 core hubs

### Arabic Dataset for Farmers' Intent Identification (Egypt ARC, IJCSIT 2022)

- **url:** https://aircconline.com/abstract/ijcsit/v14n4/14422ijcsit04.html
- **publisher:** Agricultural Research Center, Giza (paper authors)
- **contents:** 720 Arabic farmer utterances labelled with 5 intents: pest & disease detection, irrigation, fertilization, weed detection, planting timing.
- **size:** 720 records
- **format:** Not stated
- **license:** Article CC BY 3.0; dataset release not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Arabic farmer intents (Egyptian context)
- **quality notes:** Small; availability of data unclear; dialect unspecified.
- **ml use:** Intent taxonomy for routing; small evaluation set for intent classification if obtainable.
- **source page:** https://aircconline.com/abstract/ijcsit/v14n4/14422ijcsit04.html
- **found in batch:** 1 core hubs

### Multilingual Farmers' Queries and Expert Advisories for LLM/RAG chatbots (Mendeley Data, 2026)

- **url:** https://data.mendeley.com/datasets/xxzm838jn8/1
- **publisher:** Uddin, Nishi, Chowdhury (Bangladesh universities)
- **contents:** 29,982 expert-verified Q&A rows (9,994 each in English, Bengali, Chinese) on crop & fish health, fertilization, expert advice; train/val/test splits 20,987/4,497/4,498.
- **size:** 29,982 rows
- **format:** XLSX
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - no Arabic; Bangladesh context
- **quality notes:** Expert-verified; ready splits.
- **ml use:** Translate/adapt English subset; benchmark design template.
- **source page:** https://data.mendeley.com/datasets/xxzm838jn8/1
- **found in batch:** 1 core hubs

### CABI Palm Weevil Knowledge for AI (CABInternational/Palm-Weevil-Content)

- **url:** https://huggingface.co/datasets/CABInternational/Palm-Weevil-Content
- **publisher:** CABI
- **contents:** Curated multilingual practical content on palm weevil (CABI Compendium, Plant Health Cases, bioprotection records, book chapters) structured for LLM/RAG advisory use; languages incl. Arabic.
- **size:** 228 files (mostly English, 1 Arabic file observed)
- **format:** Text files
- **license:** CC BY-NC 4.0 (gated)
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** medium - red palm weevil relevant to Middle East palms; limited Arabic
- **quality notes:** Gated access; mostly English; high editorial quality. CABI also has gated Plant-Health-Content corpus (CC BY-NC 4.0).
- **ml use:** RAG knowledge for pest management answers; evaluation references.
- **source page:** https://huggingface.co/api/datasets/CABInternational/Palm-Weevil-Content (via HF API/MCP)
- **found in batch:** 1 core hubs

### CGIAR Agrifood Research Corpus

- **url:** https://huggingface.co/datasets/CGIAR/agrifood-research-corpus
- **publisher:** CGIAR
- **contents:** 40,479 agrifood research documents (34,577 full text, 5,902 abstracts), ~384M tokens, metadata incl. geography and SCiO crop/livestock tags; organised by license folder (permissive, sharealike, noncommercial, no-derivatives).
- **size:** 664 MB parquet (14 files)
- **format:** Parquet
- **license:** Per-document licenses (permissive / SA / NC / ND folders)
- **commercial reuse:** unclear
- **redistribution:** yes
- **syria relevance:** medium - includes ICARDA dry-areas research; filterable by geography (English)
- **quality notes:** No Arabic; license varies per doc - use permissive folder for commercial use.
- **ml use:** RAG corpus (filter Syria/ICARDA/dry areas); continued pre-training; synthetic QA generation.
- **source page:** https://huggingface.co/datasets/CGIAR/agrifood-research-corpus (README via HF MCP)
- **found in batch:** 1 core hubs

### Digital Green Farmer.Chat Kenya farmer queries (DigiGreen/Kenya_Agri_queries)

- **url:** https://huggingface.co/datasets/DigiGreen/Kenya_Agri_queries
- **publisher:** Digital Green
- **contents:** Anonymised real farmer queries from Farmer.Chat Telegram bot in Kenya, Sep 2023-Jun 2024.
- **size:** 100K-1M rows
- **format:** CSV
- **license:** Apache-2.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - Kenya, English; but real user query distribution
- **quality notes:** Real-world noisy queries; related CGIAR/Chi-Metrics-2024 (2,300 interaction records, Apache-2.0).
- **ml use:** Model query-style diversity; test robustness to short/noisy farmer messages after translation.
- **source page:** https://huggingface.co/datasets/DigiGreen/Kenya_Agri_queries (via HF MCP)
- **found in batch:** 1 core hubs

### AgXQA 1.1 - Agricultural eXtension QA (msu-ceco/agxqa_v1)

- **url:** https://huggingface.co/datasets/msu-ceco/agxqa_v1
- **publisher:** Michigan State University (msu-ceco)
- **contents:** 2.1K+ SQuAD-style extractive QA items on irrigation topics from US extension documents (Midwest soybean/corn).
- **size:** 2.1K+ questions
- **format:** JSON
- **license:** MIT
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - US irrigation context; method template
- **quality notes:** Human-built extractive QA.
- **ml use:** Template for building an Arabic extractive QA eval set from Syrian extension bulletins.
- **source page:** https://huggingface.co/datasets/msu-ceco/agxqa_v1 (via HF MCP)
- **found in batch:** 1 core hubs

### ArabicMMLU (MBZUAI)

- **url:** https://huggingface.co/datasets/MBZUAI/ArabicMMLU
- **publisher:** MBZUAI et al.
- **contents:** Arabic multi-task benchmark from school exams across many subjects and levels (incl. natural science).
- **size:** 10K-100K questions
- **format:** CSV/parquet
- **license:** CC BY-NC 4.0
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** low - general Arabic knowledge; only marginal agriculture content
- **quality notes:** Widely used; native Arabic.
- **ml use:** General Arabic capability regression test for the fine-tuned model.
- **source page:** https://huggingface.co/datasets/MBZUAI/ArabicMMLU (via HF MCP)
- **found in batch:** 1 core hubs

### AraDiCE ArabicMMLU - Levantine dialect (QCRI)

- **url:** https://huggingface.co/datasets/QCRI/AraDICE-ArabicMMLU-lev
- **publisher:** QCRI
- **contents:** Post-edited Levantine-dialect adaptation of ArabicMMLU for evaluating dialectal and cultural understanding.
- **size:** 10K-100K rows
- **format:** JSON
- **license:** CC BY-NC-SA 4.0
- **commercial reuse:** no
- **redistribution:** yes
- **syria relevance:** medium - Levantine (Syrian) dialect evaluation, not agriculture-specific
- **quality notes:** Human post-edited dialect data - rare for Levantine.
- **ml use:** Check the assistant understands Syrian/Levantine phrasing; dialect robustness eval.
- **source page:** https://huggingface.co/datasets/QCRI/AraDICE-ArabicMMLU-lev (via HF MCP)
- **found in batch:** 1 core hubs

### FAO AMIS Wheat Commodity Media Dataset (faodl/amis-agri-wheat)

- **url:** https://huggingface.co/datasets/faodl/amis-agri-wheat
- **publisher:** FAO (faodl)
- **contents:** Multilingual (incl. Arabic) news text chunks labelled for wheat-commodity relevance (GPT-5 nano annotations); sibling AMIS datasets for maize, rice, stocks, utilisation.
- **size:** 5.1K rows (3.6K/759/762)
- **format:** Parquet
- **license:** MIT
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - wheat market news incl. Arabic
- **quality notes:** Machine-generated labels.
- **ml use:** Classifier for filtering Arabic wheat/market news into RAG.
- **source page:** https://huggingface.co/datasets/faodl/amis-agri-wheat (via HF MCP)
- **found in batch:** 1 core hubs

### Arabic Reflection-Tuning Natural Farming Instruct (Solshine)

- **url:** https://huggingface.co/datasets/Solshine/Arabic-Reflection-Tuning-Natural-Farming-Instruct2
- **publisher:** Solshine (Hugging Face)
- **contents:** 111 synthetic Arabic prompt/response pairs on natural farming.
- **size:** 111 rows; 192 KB
- **format:** Parquet
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low - tiny synthetic Arabic farming instructions
- **quality notes:** Card warns not checked for typos/linguistic errors.
- **ml use:** At most a format example; not for training without review.
- **source page:** https://huggingface.co/datasets/Solshine/Arabic-Reflection-Tuning-Natural-Farming-Instruct2 (via HF MCP)
- **found in batch:** 1 core hubs

### ASPP Dictionary of Scientific Terms in Plant Protection (EN-AR / AR-EN-FR)

- **url:** https://asplantprotection.org/en/society-activities/glossary-of-plant-protection-terms/
- **publisher:** Arab Society for Plant Protection
- **contents:** ~10,000 plant-protection terms English–Arabic and Arabic–English (770 pp volume, PDF) plus trilingual Arabic-English-French lexicons; unified Arabic terminology agreed by ~50 scientists from 8 Arab countries.
- **size:** ~10,000+ terms
- **format:** PDF (public download links)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** Very high – standard Arabic terminology for pests, diseases, pesticides.
- **quality notes:** Expert-curated; PDF extraction needed.
- **ml use:** Bilingual glossary for terminology normalisation, query expansion, translation memory, eval of term correctness.
- **source page:** https://asplantprotection.org/en/issue-98-2-august-2026/
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Jordan Ministry of Agriculture seasonal advisories via Petra news agency (Arabic/English)

- **url:** https://petra.gov.jo/en/news/ministry-of-agriculture-issues-heatwave-advisories-for-farmers-and-livestock-breeders
- **publisher:** Jordan News Agency (Petra) relaying MoA Jordan statements
- **contents:** Short advisories to farmers: heatwave (greenhouse ventilation, irrigation timing, no midday spraying, delay grafting, livestock and bee care), flood-risk guidance, directorate-level warnings; Arabic originals with English translations.
- **size:** Dozens of items per year (estimate; not counted)
- **format:** News web pages
- **license:** Petra terms (not checked)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** High – same weather events hit southern Syria simultaneously.
- **quality notes:** Official, concise, seasonal.
- **ml use:** Templates/examples for proactive weather-linked advice; parallel AR-EN pairs.
- **source page:** https://petra.gov.jo/grades/index.php/en/news/agriculture-ministry-issues-guidelines-to-mitigate-flood-risks-amid-weather-system
- **found in batch:** 3 Lebanon Jordan Turkey and regional

### Shifaa Arabic Medical Consultations (Ahmed-Selem/Shifaa_Arabic_Medical_Consultations)

- **url:** https://huggingface.co/datasets/Ahmed-Selem/Shifaa_Arabic_Medical_Consultations
- **publisher:** Shifaa project (Hugging Face user Ahmed-Selem)
- **contents:** 84,422 real-world Arabic medical consultations (question + doctor answer) across 16 main specialisations and 585 hierarchical diagnoses
- **size:** 84,422 rows (10K-100K)
- **format:** CSV
- **license:** apache-2.0 (per HF card tag)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low directly (human medicine) - but a structural template for Arabic advisory Q&A and useful for pesticide-poisoning / zoonosis human-health questions
- **quality notes:** Human medicine, not veterinary; collected from public consultation sites - provenance of underlying content should be checked before commercial use despite apache tag
- **ml use:** Format template for Arabic consultation-style SFT; negative/transfer data for triage and 'see a doctor' behaviour; classification of question domain
- **source page:** https://huggingface.co/datasets/Ahmed-Selem/Shifaa_Arabic_Medical_Consultations
- **found in batch:** 4 Arabic text corpora

### Agriculture Agent RL Training Data (CopyleftCultivars)

- **url:** https://huggingface.co/datasets/CopyleftCultivars/Agriculture-Agent-RL-Training-Data
- **publisher:** Copyleft Cultivars
- **contents:** RL rollout/tool-use trajectories for LLM agents on natural/regenerative farming across 9-11 knowledge categories (incl. soil science); same collection as other Copyleft Cultivars SFT Q&A sets
- **size:** 1K-10K trajectories
- **format:** text/JSON
- **license:** other (see card)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** low - English, generic natural farming
- **quality notes:** Synthetic agent trajectories; licence 'other' must be read before use
- **ml use:** Template for agentic tool-use training (e.g. weather/price lookups) rather than content
- **source page:** https://huggingface.co/datasets/CopyleftCultivars/Agriculture-Agent-RL-Training-Data
- **found in batch:** 4 Arabic text corpora

### CGIAR / Digital Green Agriculture Videos QnA and Transcripts

- **url:** https://huggingface.co/datasets/CGIAR/AgricultureVideosQnA
- **publisher:** CGIAR (with Digital Green)
- **contents:** Extension video URLs with questions, reference answers, answer source (transcript/visual) and timestamps; companion AgricultureVideosTranscript set has ASR + manual transcripts and translations
- **size:** 1K-10K rows
- **format:** XLS
- **license:** apache-2.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** low - Indian languages (Hindi, Bhojpuri, Odia, Telugu, English); methodology transferable
- **quality notes:** Good ground-truth design (answer provenance + timestamps) to copy for an Arabic extension-video set
- **ml use:** Design template for building Arabic video-grounded QA from Syrian extension videos; evaluation schema
- **source page:** https://huggingface.co/datasets/CGIAR/AgricultureVideosTranscript
- **found in batch:** 4 Arabic text corpora

### Agricultural Voices Syria (AVS) - Arabic extension video/podcast series for NW Syria

- **url:** https://agricultural-voices.sussex.ac.uk/?p=549
- **publisher:** Agricultural Voices Syria project, University of Sussex (Sussex Sustainability Research Programme)
- **contents:** 15 Arabic episodes for farmers in Northwest Syria: conservation agriculture, safflower, banana in orchards, wheat & food security, alfalfa fodder, grapes, hydroponics, solar irrigation, beekeeping, seedling nurseries, water buffalo, palm seedlings, olive pomace, summer vegetables, dairy; English transcript PDFs (e.g. Episode 1 'Alternative crops': anise, cumin, saffron, lentils, soybean, mushrooms, citrus marketing; 7 pages); Arabic press release
- **size:** 15 episodes; transcripts ~7 pages each (at least Episode 1 confirmed)
- **format:** YouTube video + PDF transcripts (English, machine-translated quality)
- **license:** Not stated
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** very high - made for and with Syrian farmers, Syrian experts, Syrian dialect audio
- **quality notes:** Transcripts are English and garbled; Arabic audio could be re-transcribed with Arabic ASR to get authentic Syrian spoken agricultural Arabic; ask project for permission; project also ran a 30 Apr 2025 University of Aleppo workshop on agricultural extension (Arabic report) recommending digital/AI advisory platforms and early-warning systems
- **ml use:** Source of Syrian-dialect farming speech (ASR) and topic list for question generation; evaluation prompts
- **source page:** https://www.sussex.ac.uk/broadcast/read/56864
- **found in batch:** 4 Arabic text corpora

### ArSyra Levantine (Shami) Arabic dataset (ArSyra/arsyra-levantine) and related ArSyra dialect sets

- **url:** https://huggingface.co/datasets/ArSyra/arsyra-levantine
- **publisher:** ArSyra (Hugging Face organisation)
- **contents:** Expert-curated Levantine Arabic text from Syria, Lebanon, Jordan and Palestine for language modelling and sentiment; same publisher has gated instruction-tuning, questions, chatbot, food and local-knowledge (prices/entities) sets
- **size:** 10K-100K rows (levantine); others 1K-10K
- **format:** text (gated, manual approval)
- **license:** cc-by-nc-sa-4.0
- **commercial reuse:** no
- **redistribution:** no
- **syria relevance:** medium-high - Syrian colloquial Arabic (how farmers actually phrase questions); not agriculture-specific
- **quality notes:** Gated; non-commercial; check provenance; useful for dialect robustness only
- **ml use:** Dialect adaptation and evaluation of colloquial query understanding
- **source page:** https://huggingface.co/datasets/ArSyra/arsyra-levantine
- **found in batch:** 4 Arabic text corpora

## tree_cover_forest (9)

### Hansen / UMD Global Forest Change v1.12 (2000-2024) and v1.13 (to 2025)

- **url:** https://developers.google.com/earth-engine/datasets/catalog/UMD_hansen_global_forest_change_2024_v1_12
- **publisher:** University of Maryland GLAD / Google / USGS / NASA
- **contents:** ~30 m Landsat-based tree canopy cover 2000 (% of vegetation taller than 5 m), annual loss year (2001-2024), gain (2000-2012 only), first/last Landsat composites, data mask. v1.12 superseded by UMD/hansen/global_forest_change_2025_v1_13.
- **size:** Global 10x10 degree tiles
- **format:** GeoTIFF; GEE Image
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - the basis of the Global Forest Watch Syria statistics; captures conflict-era forest loss in Latakia/Hama/Idlib and the 2020 fire year
- **quality notes:** 'Loss' includes fire, logging and orchard clearing without cause; olive orchards with low canopy may fall below 30% canopy thresholds; gain band outdated. [redistribution: yes (attribution)]
- **ml use:** Label source for 'lost trees' (year of loss) to train/evaluate a Sentinel-2 tree-loss detector; stratify Syrian governorate statistics for the review site; combine with FIRMS to separate fire loss from cutting.
- **source page:** https://developers.google.com/earth-engine/datasets/catalog/UMD_hansen_global_forest_change_2024_v1_12
- **found in batch:** 2 HDX and remote sensing

### Global Forest Watch / Our World in Data - Syria annual tree cover loss statistics (2001-2024)

- **url:** https://ourworldindata.org/grapher/tree-cover-loss
- **publisher:** Global Forest Watch (WRI) via Our World in Data; mirrored by geofactbook.com
- **contents:** Annual tree cover loss for Syria (ha): e.g., 2012 5,360; 2015 2,390; 2017 2,140; 2020 3,030; 2021 2,850; 2023 2,440; 2024 985 - sum 2001-2024 about 30,270 ha (our sum of the listed yearly values). World Bank GOODS notebook (GFW Admin-1 CSV): 26,576 ha lost 2000-2021, Lattakia 14,045 ha (53%), Hamah 7,524 ha (28%), Idlib 2,630 ha (10%). GFW/Global Nature Watch dashboard meta: 110 kha natural forest in 2020 (0.58% of land).
- **size:** Small CSV
- **format:** CSV/chart; GFW dashboard downloads
- **license:** unclear - geofactbook says the underlying data cannot be republished; GFW data generally CC BY 4.0 (not verified on these pages)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - headline numbers the assistant and reviewers will be asked about (how much Syrian forest was lost, where)
- **quality notes:** Threshold not stated on mirror pages (GFW default is >30% canopy). GFW dashboard page now redirects to globalnaturewatch.org and its meta text had an unfilled '{year}' placeholder.
- **ml use:** Reference answers for the review site; governorate-level targets to sanity-check a custom Sentinel-2 tree-loss model.
- **source page:** https://geofactbook.com/countries/syrian-arab-republic/tree-cover-loss ; https://worldbank.github.io/goods-template/notebooks/syria-forest-cover/README.html ; https://globalnaturewatch.org/dashboards/country/SYR/
- **found in batch:** 2 HDX and remote sensing

### PAX 'Axed and Burned' (2023) - conflict-caused deforestation and orchard loss in Syria

- **url:** https://paxforpeace.nl/media/download/PAX_axed_and_burned.pdf
- **publisher:** PAX (Najim, Zwijnenburg, Nahas, Jaramillo Vasquez)
- **contents:** Remote-sensing report (Hansen/GFW, Sentinel-2, Landsat, Planet 3 m, Google Earth VHR, VIIRS FIRMS, Copernicus land cover; RF/SVM classification in GEE). Figures: western Syria lost ~45,320 ha (>36%) tree cover 2011-2021 (Latakia, Hama, Homs, Idlib); 2020 fires burned ~73,760 ha (27,480 Latakia, 41,450 Hama); ~3,900 ha orchards (mostly olive) lost in Idlib/Homs/Hama by 2014; Palmyra green belt -52% 2013-2021; Damascus Ghouta green belt -18% 2010-2018; Afrin 27 ha patch -43% 2018-2021; reported 500,000 olive trees cut in Afrin could not be verified by imagery.
- **size:** PDF report (~120k characters)
- **format:** PDF
- **license:** unclear (not stated in portion read)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - the most detailed public synthesis of Syrian forest and orchard loss, with site lists (Kurd Mountains, Mount Barsa, Jabar)
- **quality notes:** NGO report; underlying classification data not shown as shared in portion read; PAX's 2020 fire hectare figures differ from other sources.
- **ml use:** Identifies hotspot sites and dates for building a labelled 'lost trees' validation set; factual material for reviewer-checked answers on deforestation drivers (firewood, charcoal licences, fires).
- **source page:** https://paxforpeace.nl/media/download/PAX_axed_and_burned.pdf
- **found in batch:** 2 HDX and remote sensing

### STJ & Lelun: 'Satellite Images Reveal Extensive Logging in 114 Forest Patches in Afrin' (2023)

- **url:** https://stj-sy.org/en/syria-satellite-images-reveal-extensive-logging-in-114-forest-patches-in-afrin/
- **publisher:** Syrians for Truth and Justice (STJ) and Lelun Association
- **contents:** Open-source investigation matching 72 satellite images with 36 interviews; 114 verified logged forest sites in Afrin (57 high, 42 moderate, 15 low degradation); map of sites; estimates of tens of thousands of trees cut since 2018; 73-page PDF. Olive orchard clearing explicitly excluded (separate report planned).
- **size:** Web article + 73-page PDF
- **format:** HTML/PDF with maps
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - site-level evidence of tree loss in Afrin
- **quality notes:** Imagery provider/resolution/dates not given in article; coordinates not listed in text (map only). Advocacy source - use as leads, verify with Sentinel-2/Hansen.
- **ml use:** Candidate locations to digitise validation polygons for a tree-loss detector in NW Syria.
- **source page:** https://stj-sy.org/en/syria-satellite-images-reveal-extensive-logging-in-114-forest-patches-in-afrin/
- **found in batch:** 2 HDX and remote sensing

### VHRTrees - tree detection benchmark on <=0.5 m Google Earth imagery (western Turkey)

- **url:** https://github.com/RSandAI/VHRTrees
- **publisher:** Istanbul Technical University et al. (Topgul, Sertel et al., Frontiers in Forests and Global Change 2025)
- **contents:** 1,471 RGB patches (256x256) with 25,966 labelled tree boxes from Karacabey (Bursa) and Izmir sites (Mediterranean forest incl. olive); YOLOv5/7/8/9 weights; best YOLOv8m F1 0.932, mAP50 0.934.
- **size:** 1,471 patches (README inconsistent: also says 218 images of 1920x1080)
- **format:** Images + YOLO-style boxes (format not stated); weights on Google Drive
- **license:** not stated (article CC BY; repo no licence file)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Mediterranean tree types and terrain similar to Syria's coast and Afrin/Idlib olive belts
- **quality notes:** Google Earth imagery licence limits reuse of images; dataset download link not on repo page.
- **ml use:** Pretrained tree detector to count individual olive/forest trees on VHR snapshots of Syrian orchards (where VHR is available, e.g., review-site evidence), then compare counts before/after to quantify 'lost trees'.
- **source page:** https://www.frontiersin.org/articles/10.3389/ffgc.2024.1495544/full ; https://github.com/RSandAI/VHRTrees
- **found in batch:** 2 HDX and remote sensing

### Regional olive tree mapping with multi-temporal Sentinel-1 + Sentinel-2 (Akcay et al. 2023, Izmir, Turkey)

- **url:** https://eprints.soton.ac.uk/485894/
- **publisher:** Akcay, Aksoy, Kaya, Sertel, Dash (Int. J. Remote Sensing 44(23):7338-7364)
- **contents:** GEE Random Forest on three monthly S1+S2 composites per year (2017-2021), 7 classes incl. olives; final map OA 98%, olive producer accuracy 93%; district olive area vs TUIK statistics R2 0.60.
- **size:** Article
- **format:** Article (accepted manuscript restricted until Nov 2024)
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high (method) - Izmir olive landscape is a close analogue of Syrian olive belts (Idlib, Afrin, Aleppo, Latakia); directly transferable workflow
- **quality notes:** No dataset released per page.
- **ml use:** Blueprint for the Syria olive-orchard mapping step: S1+S2 phenological composites -> RF; evaluate against MoAAR olive area by governorate.
- **source page:** https://eprints.soton.ac.uk/485894/
- **found in batch:** 2 HDX and remote sensing

### Detecting olive grove abandonment with Sentinel-2 NDVI time series (Volpi et al. 2023, Tuscany)

- **url:** https://iris.santannapisa.it/retrieve/44cab035-c141-4cc1-873e-c136af4ab24a/Volpi%20et%20Al.2023.pdf
- **publisher:** Volpi, Marchi, Petacchi, Hoxha, Guidotti (Smart Agricultural Technology 3, 2023)
- **contents:** Random Forest on 10-day Sentinel-2 NDVI series (65 images, 2020) with 751 field points; accuracy 0.85 on test and independent validation; web tool.
- **size:** Article
- **format:** PDF
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium (method) - abandonment of olive groves is a key Syrian issue (displacement, Afrin/Idlib)
- **quality notes:** Data not released.
- **ml use:** Method for 'abandoned vs managed vs lost olive grove' classes in Syria using NDVI seasonality.
- **source page:** https://iris.santannapisa.it/retrieve/44cab035-c141-4cc1-873e-c136af4ab24a/Volpi%20et%20Al.2023.pdf
- **found in batch:** 2 HDX and remote sensing

### Sub-national mapping of individual olive trees with VHR imagery and deep learning (Lin et al. 2024, northern Morocco)

- **url:** https://experts.umn.edu/en/publications/sub-national-scale-mapping-of-individual-olive-trees-integrating-/
- **publisher:** Lin, Zhou, Yin, Bouabid, Mulla, Benami, Jin (ISPRS J. Photogramm. Remote Sens. 217:18-31)
- **contents:** Transformer vs CNN models on DigitalGlobe VHR (2018-2022) mapping individual olive trees over ~110,000 ha of olive plantings in six Moroccan provinces; transformers performed better.
- **size:** Article
- **format:** Article
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium (method) - dryland smallholder olive systems comparable to Syria
- **quality notes:** Data/code availability not stated; relies on commercial VHR.
- **ml use:** Shows individual-tree counting is feasible at province scale when VHR is available; informs a 'count trees before/after' module for the review site.
- **source page:** https://experts.umn.edu/en/publications/sub-national-scale-mapping-of-individual-olive-trees-integrating-/
- **found in batch:** 2 HDX and remote sensing

### Meta / WRI High Resolution 1 m Global Canopy Height Map

- **url:** https://gee-community-catalog.org/projects/meta_trees/
- **publisher:** Meta (Data for Good) and World Resources Institute
- **contents:** 1 m canopy height predicted from Maxar imagery (2009-2020, ~80% from 2018-2020) with a DINOv2 self-supervised ViT + decoder trained on aerial lidar; MAE 2.8 m.
- **size:** Global tiles (AWS open data registry)
- **format:** COG; GEE ImageCollection projects/sat-io/open-datasets/facebook/meta-canopy-height
- **license:** CC BY 4.0
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - 1 m heights can resolve individual olive/pistachio trees and forest crowns in Syria around 2018-2020, a pre-loss baseline for recent cutting (e.g., Afrin after 2018, 2020/2025 fire areas)
- **quality notes:** Single epoch, variable image dates per location; small orchard trees (<3 m) may be underestimated. [redistribution: yes (attribution)]
- **ml use:** Baseline tree inventory: count tree crowns per field in the baseline year, then compare with Sentinel-2/Dynamic World signals after to estimate number of trees lost; training targets for a Sentinel-2 canopy-height/tree-fraction regressor.
- **source page:** https://gee-community-catalog.org/projects/meta_trees/
- **found in batch:** 2 HDX and remote sensing

## veterinary (1)

### Veterinary Medicine Conversational Dataset (viggovet/Veterinary-Med)

- **url:** https://huggingface.co/datasets/viggovet/Veterinary-Med
- **publisher:** viggovet (Hugging Face organisation)
- **contents:** Conversational veterinary Q&A pairs covering 58 vet categories and 911 specific domains (e.g. canine cardiology)
- **size:** 100K-1M rows
- **format:** JSON
- **license:** cc-by-nc-sa-4.0; gated (manual approval)
- **commercial reuse:** no
- **redistribution:** unclear
- **syria relevance:** low-medium - English, companion-animal heavy; some livestock domains
- **quality notes:** Likely synthetic/LLM-generated; gated access; English only - would need translation and expert review
- **ml use:** Seed for translating/adapting livestock Q&A; evaluation prompts for vet reviewers
- **source page:** https://huggingface.co/datasets/viggovet/Veterinary-Med
- **found in batch:** 4 Arabic text corpora

## water_irrigation (7)

### IrrEM - Irrigation in the eastern Mediterranean: seasonal 30 m irrigated land maps 2000-2025

- **url:** https://essd.copernicus.org/preprints/essd-2026-603/essd-2026-603.pdf
- **publisher:** Adrah, Brocca, Senkardesler, Yin (ESSD preprint); data on Zenodo 10.5281/zenodo.17574601
- **contents:** Annual seasonal (summer May-Sep; winter Oct-Apr excl. Dec-Feb) irrigated vs non-irrigated maps covering ALL of Syria, southern Turkey, northern Jordan; ancillary layers (observation counts, irrigation events, OPTRAM params, reference data); GEE viewer and GitHub code.
- **size:** 26 years x 2 seasons at 30 m (size not stated)
- **format:** Raster (Zenodo); GEE app; code on GitHub
- **license:** Not stated in preprint text (check Zenodo record)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - the only multi-decade Syria-wide irrigated-area map found; covers Euphrates, Khabur, Balikh
- **quality notes:** Irrigated-class F-scores 0.67-0.85; preprint under review.
- **ml use:** Irrigation-status features per location; answering 'is this area irrigated?'; evaluating water-related advice.
- **source page:** https://essd.copernicus.org/preprints/essd-2026-603/essd-2026-603.pdf
- **found in batch:** 1 core hubs

### FAO WaPOR v3 (water productivity, actual ET, biomass, land cover) - Near East coverage

- **url:** https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data/en
- **publisher:** FAO
- **contents:** Remote-sensing water accounting: AETI, reference ET, NPP, total biomass, water productivity, land cover, phenology, soil moisture, precipitation. Level I global 300 m; Level II 100 m for Africa & Near East box (30W-65E, 40S-40N); Level III 20 m selected schemes (Iraq, Jordan, Egypt etc., Syria not listed).
- **size:** Not stated
- **format:** Raster via WaPOR portal, APIs, GEE
- **license:** Open access; license not stated on page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Syria lies within Level II box (not explicitly confirmed)
- **quality notes:** Verify Syria coverage in catalogue.
- **ml use:** Crop water use/irrigation efficiency features; grounding for irrigation scheduling answers.
- **source page:** https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data/en
- **found in batch:** 1 core hubs

### FAO AQUASTAT - Syria country profile & 'Irrigation in the Middle East region in figures' (2009)

- **url:** https://www.fao.org/4/i0936e/i0936e00.pdf
- **publisher:** FAO AQUASTAT
- **contents:** Country profile of Syrian water resources, water use, irrigation and drainage development, policies; regional figures (e.g. ~2,246 million m3/yr reused drainage water; 375 m3/inhabitant IRWR in 2005; Al Tabka dam 11.2 km3); AQUASTAT database of country statistics.
- **size:** Report (FAO Water Reports 34)
- **format:** PDF; AQUASTAT database
- **license:** AQUASTAT data CC BY 4.0 per FAO DB terms; report license not stated
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** high - Syria irrigation/water baseline
- **quality notes:** 2008 survey, dated; profiles updated every 5-10 years.
- **ml use:** RAG grounding for water-scarcity and irrigation-method questions.
- **source page:** https://www.fao.org/4/i0936e/i0936e00.pdf ; https://www.fao.org/aquastat/ar/countries-and-basins/ ; https://www.fao.org/contact-us/terms/db-terms-of-use
- **found in batch:** 1 core hubs

### ICARDA/MELDATA: Agricultural statistics under different water management conditions - Syria, Iraq, Turkey (2002, 2006, 2008)

- **url:** https://hdl.handle.net/20.500.11766.1/WWZNPN
- **publisher:** ICARDA (MELDATA Dataverse)
- **contents:** First four major crops per area: crop, cultivated area, season, irrigation classification and water source, planting/harvest periods, cropping intensity, rotation, yield, market price (Euphrates-Tigris water management project).
- **size:** Not stated
- **format:** Dataverse (format not stated)
- **license:** Not stated on mirror page
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - Syrian crop calendars and irrigation practice by crop
- **quality notes:** Read via OAI mirror; years 2002-2008. [Also described in batch 3 Lebanon Jordan Turkey and regional: Old but rare structured Syria data.]
- **ml use:** Crop calendar/irrigation grounding for planting-date and water-source questions.
- **source page:** https://krishi.icar.gov.in/ohs-2.3.1/index.php/record/view/658702
- **found in batch:** 1 core hubs

### Syria Waterways (OpenStreetMap export, HOT)

- **url:** https://response.reliefweb.int/whole-syria/data?page=1
- **publisher:** OpenStreetMap contributors (HDX export)
- **contents:** OSM water features: waterways (rivers, canals, ditches), water bodies, wetlands. Companion OSM exports: roads, buildings (~1.5 M), populated places, POIs.
- **size:** unclear ('Download + 11 more')
- **format:** Shapefile, GeoPackage, KML etc. (HOT export formats; exact unclear)
- **license:** ODbL (OpenStreetMap; licence not restated on listing)
- **commercial reuse:** yes
- **redistribution:** yes
- **syria relevance:** medium - canal network of the Euphrates/Khabur/Orontes irrigation schemes partly mapped
- **quality notes:** Completeness of irrigation canals uneven; posted 15 Sep 2024. [commercial_reuse: yes (ODbL, share-alike)] [redistribution: yes (ODbL attribution + share-alike)]
- **ml use:** Canal/river proximity as a feature for irrigated-vs-rainfed classification; villages layer for geocoding farmer questions.
- **source page:** https://response.reliefweb.int/whole-syria/data?page=1
- **found in batch:** 2 HDX and remote sensing

### Impact of the Syrian refugee crisis on land use and transboundary water (Mueller et al. 2016, PNAS) - Yarmouk irrigated cropland maps

- **url:** https://pmc.ncbi.nlm.nih.gov/articles/PMC5206523
- **publisher:** Mueller, Yoon, Gorelick, Avisse, Tilmant (PNAS 113(52))
- **contents:** Landsat 7 classification of irrigated cropland in Syrian and Jordanian Yarmouk basin 2000-2015 and reservoir storage; Syrian irrigated land fell ~47% relative to Jordan after 2013; Syrian reservoir storage -49% vs Golan 2013-2015.
- **size:** Article + SI
- **format:** Article
- **license:** unclear (not visible in portion read)
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** high - quantified irrigation abandonment in southern Syria
- **quality notes:** Difference-in-differences design; older Landsat 7.
- **ml use:** Reference method/figures for irrigated-area change detection; reviewer reference.
- **source page:** https://pmc.ncbi.nlm.nih.gov/articles/PMC5206523
- **found in batch:** 2 HDX and remote sensing

### Impact of the Syrian conflict on irrigated agriculture in the Orontes Basin (Jaafar et al. 2015)

- **url:** https://agris.fao.org/search/en/records/67dae656677d8be0233c34f7
- **publisher:** Jaafar, Zurayk, King, Ahmad, Al-Outa (Routledge; doi 10.1080/07900627.2015.1023892)
- **contents:** Vegetation-index estimation of irrigated summer crop yields (2013) and conflict hotspots; irrigated production fell ~15-30% in the Syrian Orontes basin 2000-2013; hotspots Idleb, Homs, Hama, Daraa, Aleppo.
- **size:** Article
- **format:** Article
- **license:** unclear
- **commercial reuse:** unclear
- **redistribution:** unclear
- **syria relevance:** medium - Ghab/Orontes irrigated plains
- **quality notes:** Satellite source not stated in AGRIS abstract.
- **ml use:** Background and validation figures for irrigation-change models in the Ghab plain.
- **source page:** https://agris.fao.org/search/en/records/67dae656677d8be0233c34f7
- **found in batch:** 2 HDX and remote sensing

