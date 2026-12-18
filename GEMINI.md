<!-- BEGIN COREFORGE-CF10-INSTRUCTIONS -->
## CoreForge 10
- Skip 1-5 files, rg -n, existing scripts, media/UI, or routing_skip_recommended.
- cf10_multicore_batch (coreforge-cf10 skill; no items):
  - PDF/DOCX/XLSX (2+/8+p): structured_doc_extract
  - Logs (5MB+): large_file_reduce; SLA: partner_compute
  - HTML/MD (15+): document_chunk_extract; OCR (4+): gpu_vision_ocr
  - Search (6+, synonyms): gpu_semantic_index; regex/AST/secrets: codebase_file_scan
  - SQL/D1: d1_sql_pack, property_contact_etl; geo (150k+): gpu_spatial_matrix
- Trust OK sink/text outputs; do not re-read images/PDFs.
<!-- END COREFORGE-CF10-INSTRUCTIONS -->
