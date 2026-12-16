<!-- BEGIN COREFORGE-CF10-INSTRUCTIONS -->
## CoreForge 10
- Skip 1-5 files, `rg -n`, existing scripts, PDF/media/UI, or `routing_skip_recommended` -> direct.
- `cf10_multicore_batch` (`coreforge-cf10` skill; no `items`):
  - Code/JSONL search (`>=6`, synonyms): `gpu_semantic_index`
  - Regex/AST/secrets (`>=6`, cap `700`): `codebase_file_scan`
  - HTML/MD chunks (`>=15`, cap `450`): `document_chunk_extract`
  - CSV/JSON SQL/D1: `d1_sql_pack`, `property_contact_etl`; logs: `partner_compute`
  - OCR (`>=4` text): `gpu_vision_ocr`; geo (`>=150k`): `gpu_spatial_matrix`
<!-- END COREFORGE-CF10-INSTRUCTIONS -->
