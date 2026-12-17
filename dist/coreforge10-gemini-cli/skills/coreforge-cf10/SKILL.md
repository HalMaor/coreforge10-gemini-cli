---
name: coreforge-cf10
description: Full-spectrum local multi-core CPU SIMD + GPU batch cookbook tuned for Google Gemini CLI: synonym-expanded code & JSONL/ticket search, regex/Python-AST/hidden-secret scans, dirty HTML->SQLite/JSONL leads, Markdown RAG chunking, any-schema CSV/JSON->SQLite & <100KB D1 UPSERT SQL, NDJSON log/SLA audits, Vision OCR, and spatial joins.
---

# CoreForge 10 v2.2.1 — Full-Spectrum Gemini CLI Cookbook (`coreforge-cf10`)

CoreForge 10 offloads local batch work to your machine's compiled Tri-Pool engine (`data`, `publishing`, `gpu`) via `cf10-mcp` (`CF10_AGENT_CLIENT=gemini-cli`).

## 1. When to Stay on Native Gemini Tools (Negative Controls)
- **`1–5` known files, `git diff`/`git log`, or code edits:** Use native file reads, `git`, and edit tools.
- **Known Identifier / Symbol Lookup:** Use `rg -n` + short line-window reads.
- **Existing Efficient Script:** Run the existing project script directly.
- **PDFs, Audio, Video, or UI/CSS Visual Layout Checks:** `.pdf`, `.mp3`, `.mp4`, `.wav` are skipped by CF-10's binary filter—use Gemini's native multimodal file reader (`PDF medium = 560` tok/page, `audio = 25` tok/s) and keep UI/layout checks (`1–3` images) on native Gemini vision.
- **Below-Break-Even Skip (`routing_skip_recommended`):** Returns `executed: false`, `side_effects_performed: false`—immediately run `recommended_tool`.

## 2. Gemini CLI Execution Rules & Safeguards
1. **Never Paste Bulk `items` Inline:** Pass `shared_config.root_dir` or `shared_config.input_path` (`.json`, `.jsonl`, `.ndjson`, `.csv`).
2. **Gemini LLM Query-Synonym Expansion (`1/3 -> 3/3` Lift):** Expand conceptual questions into `5–8` technical/domain synonyms inside `shared_config.queries` (`max_summary_tokens: max(750, 450 * len(queries))`).
3. **Subdirectory Scoping (`fnmatch` Guard):** Scope subdirectories via `"root_dir": "/abs/repo/subdir"` + `"include_exts": [".py"]`—never `"glob": "subdir/**/*.py"`.
4. **Monorepo `> 5,000`-File, `> 125,000`-Row CSV, Empty-Dir, & `> 8 MiB` File Guards:** Watch `input_resolution.input_sliced_by_cap` (shard above `5,000` items); on `d1_sql_pack` loads above `125,000` rows, raise `"pack_chunk_rows": 100` (up to `250`); treat `0`-resolved-item `items must contain 1..5000 records` responses as an empty/filtered folder rather than a license failure; and raise `"max_file_bytes": 67108864` (`64 MiB`) when `truncated_file_count > 0`.
5. **CLI Flag Note & Slash Shortcuts:** In shell `cf10 run-batch`, use `--output-sink` / `--sqlite-sink` (MCP JSON uses `output_sink_path` / `sqlite_sink_path`). Built-in CLI commands: `/cf10:status`, `/cf10:audit`, `/cf10:extract`, `/cf10:logs`, `/cf10:csv_sql`.

## 3. Proven Gemini CLI Recipes (`cf10_multicore_batch`)
1. **Code OR Ticket/CRM JSONL/CSV Search (`gpu_semantic_index`, `>= 6` items):** `{"root_dir": "/abs/repo"}` (or `"input_path": "/abs/tickets.jsonl"`), `"queries": ["5-8 technical synonyms"], "top_k": 1, "semantic_chunk_chars": 1400, "max_summary_tokens": max(750, 450 * len(queries))`.
2. **Regex Audit, Hidden Secret Sweep, OR Python AST Syntax/Arch Map (`codebase_file_scan`, `>= 6` files):**
   - Regex audit: `{"root_dir": "/abs/repo", "regex_rules": {...}, "max_summary_tokens": 700}`.
   - **Pre-commit secret scan (`.env*`, `.github/*`):** Add `"include_hidden": true`.
   - **Python AST `SyntaxError` + class/function/import index:** Omit `regex_rules`, set `"include_exts": [".py"], "sink_scope": "unique_all", "max_summary_tokens": 700`, `"output_sink_path": "/abs/arch.jsonl"`.
3. **Dirty HTML -> `.jsonl`/`.sqlite` Leads OR Markdown RAG Chunks (`document_chunk_extract`, `>= 15` pages on Gemini CLI):**
   - HTML leads: `{"input_path": "/abs/pages.json", "sink_table": "leads", "max_summary_tokens": 450}`, `"output_sink_path": "/abs/leads.sqlite"` (or `.jsonl`).
   - **Markdown/TXT RAG chunking (non-contact docs):** Set `"sink_scope": "unique_all", "sink_include_chunks": true, "chunk_chars": 1000, "overlap_chars": 150`.
4. **Any-Schema CSV/JSON -> SQLite OR `< 100 KB` D1 `UPSERT` SQL (`d1_sql_pack` & `property_contact_etl`):**
   - Generic CSV/JSON: `adapter: "d1_sql_pack"`, `{"input_path": "/abs/data.csv", "table": "t", "normalize_contacts": false, "conflict_mode": "upsert", "conflict_target": ["id"], "pack_chunk_rows": 100, "max_summary_tokens": 500}`, `"output_sink_path": "/abs/sql.jsonl"` (or `"/abs/db.sqlite"` with `conflict_mode: "replace"`).
   - 15-col contact ETL (`>= 3,500` rows for local SQLite speed): `adapter: "property_contact_etl"`, `"normalize_contacts": true`, `"sqlite_sink_path": "/abs/out.sqlite"`.
5. **NDJSON/CSV Server Log & SLA Anomaly Audit (`partner_compute`, `>= 6` events):** `{"input_path": "/abs/logs.jsonl", "required_fields": [...], "numeric_thresholds": {"latency_ms": 500}, "regex_rules": {"err": "HTTP 50[0-9]|Deadlock"}, "max_summary_tokens": 600}`, `"output_sink_path": "/abs/anomalies.jsonl"`.
6. **Batch Text OCR (`gpu_vision_ocr`, `>= 4` PNG/JPG/WebP/TIFF panels):** `{"root_dir": "/abs/imgs", "uses_language_correction": false, "max_summary_tokens": 600}`, `"output_sink_path": "/abs/ocr.jsonl"`.
7. **Spatial Joins & Self-Clustering (`gpu_spatial_matrix`, `>= 150,000` pairs):** Omit `anchors` for `N × N` self-clustering; if `> 25` anchors live in `anchors.json`, run `~/.local/bin/cf10 run-batch` from shell to avoid pasting anchors in LLM output tokens.
