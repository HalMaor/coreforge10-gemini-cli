# CoreForge 10 (`CF-10`) — Google Gemini CLI Extension (`coreforge-cf10`)

Gemini-tuned **Google Gemini CLI Extension** (`gemini-extension.json` + `GEMINI.md` context rule + `skills/coreforge-cf10/SKILL.md` + `/cf10:*` custom `.toml` slash commands) driving your locally installed **CoreForge 10 (`CF-10 >= 2.2.1`)** sealed engine (`CF10_AGENT_CLIENT=gemini-cli`).

- **Contract:** `accurate-ventures.cf10-plugin-contract.v1` (`20-CF10-PLUGIN-INTEGRATION-CONTRACT.md`)
- **Publisher / Licensor:** Accurate Ventures LLC (`CoreForge 10 LLC` — https://coreforge10.com)
- **Signed Claims Source:** `cf10-claims.v2.json` (`coreforge10.claims.v2`, SHA-256 `6aac60fd6431df5105a237fe07ed6fd7e6b4af640fa646743452458e60d9cac2`)
- **Gemini Empirical Range-Tuning Receipt:** `GEMINI-RANGE-TUNING-REPORT-20261216.md`

---

## 1. Gemini CLI Specific Tuning Over the Constant `CF-10 v2.2.1` Engine

1. **Eager-Standing Break-Even Calibration (`611` standing tokens = `412` eager `tools/list` + `199`-token `GEMINI.md`):** Sets dirty HTML lead extraction break-even to **`>= 15` pages** (`max_summary_tokens: 450`, where Gemini CLI crosses `1.06×` all-in at `15` pages up to `66.5×` at `1,000` pages), multi-rule audit cap to **`700`** (`37%` leaner wire response with `100%` exact totals + top-3 hotspots across `6–1,200` files), multi-query keyword cap to **`max(750, 450*queries)`**, local 15-column SQLite speed threshold to **`>= 3,500` rows**, and Metal spatial join threshold to **`>= 150,000` pairs**.
2. **Bundled Gemini CLI Slash Commands (`commands/cf10/*.toml`):** Provides `/cf10:status`, `/cf10:audit <target>`, `/cf10:extract <source>`, `/cf10:logs <events>`, and `/cf10:csv_sql <table_csv>` preconfigured with Gemini CLI's tuned budgets.
3. **Gemini 4 Multimodal Split:** Keeps UI/CSS/layout debugging (and `1–3` images) on native Gemini vision while offloading `>= 4` text/table screenshots to `gpu_vision_ocr`.

---

## 2. Prerequisites & Local Installation

Install the sealed **CoreForge 10 (`CF-10 >= 2.2.1`)** binary at `~/.local/bin/cf10` and `~/.local/bin/cf10-mcp` (72-hour local trial or active `Ed25519` license key via https://coreforge10.com).

```bash
# Native Gemini CLI install from local path or public GitHub wrapper repo
gemini extensions install ./plugins/gemini-cli

# Or sandbox-safe Python 3 stdlib installer (--home, --dry-run, --check, --uninstall)
python3 scripts/install_gemini_cli_extension.py --dry-run
python3 scripts/install_gemini_cli_extension.py
python3 scripts/install_gemini_cli_extension.py --check
python3 scripts/install_gemini_cli_extension.py --uninstall
```

---

## 3. Publishing to the Official Gemini CLI Extension Gallery (`geminicli.com/extensions`)

1. Push this open wrapper directory (`gemini-extension.json` at repository root, zero binaries or engine source) to a dedicated **public GitHub repository** (e.g., `HalMaor/coreforge10-gemini-cli`).
2. Add the GitHub repository topic **`gemini-cli-extension`** and publish tagged GitHub Release **`v2.2.1`**.
3. The official Gemini CLI gallery crawler automatically indexes tagged `gemini-cli-extension` repositories on its daily schedule, enabling global 1-command installs:
   `gemini extensions install https://github.com/HalMaor/coreforge10-gemini-cli`

---

## 4. Network & Data-Handling Disclosure (`21-CF10-ENGINE-HUB-DATA-DISCLOSURE-AND-GIT-INSTALL-GUIDE.md`)

- **Privacy Notice:** https://coreforge10.com/privacy/
- **100% Local Processing:** Zero source files, prompts, filenames, HTML pages, CSV/SQL rows, screenshots, OCR text, or local telemetry ever leave your machine during `cf10-mcp` or `cf10 run-batch` execution.
- **Public Binary Installer:** `curl -fsSL https://codeforge-cf10-hub.albatross-weather-storm-catalog.workers.dev/install.sh | sh`
- **License Endpoints (`2` total):**
  1. `POST /v1/license/activate` — runs **only** when the user explicitly executes `cf10 activate --license-key <KEY>`, sending `{license_key, machine_fingerprint_sha256, binary_version, cores_detected, client_epoch}` and saving `node_lease.signed.json` locally.
  2. `GET /v1/license/crl` — read-only fetch of Accurate Ventures LLC's Ed25519-signed revocation list (`0` query params, `0` user or machine identifiers sent; `14-day` paid / `72h` trial offline grace).

---

## 5. License & Legal

- **Google Gemini CLI Extension Wrapper (this repository):** Licensed under the [MIT License](LICENSE). The MIT License applies solely to the plain-text extension manifest, context rule, `.toml` slash commands, installer script, and skill instructions in this repository.
- **CoreForge 10 Engine (`cf10` / `cf10-mcp`):** Separately installed proprietary compiled software (`© 2026 CoreForge 10 LLC & Accurate Ventures, LLC. All Rights Reserved. U.S. Patent Pending.`), governed by the CoreForge 10 Engine License Agreement at https://coreforge10.com — not licensed under the MIT License.
- **Trademarks & Contact:** `CoreForge 10™` and `CodeForge 10™` are trademarks of Accurate Ventures, LLC. No trademark rights are granted by the wrapper license. Support: `admin@coreforge10.com`.
