# CoreForge 10 (`CF-10`) — Google Gemini CLI Extension (`v0.5.4`)

## Get your first result

The free connector needs the CoreForge 10 engine on the computer that runs the job. A new user can try it free for 14 days without a payment card.

**Using an assistant?** Once the connector is enabled, ask it this.

> Check `cf10_multicore_status` on this computer. If setup is needed, tell me what is missing and ask before installation. Let me handle the terms and any private key myself. Then check again and ask before running a temporary sample. Show me the measured result.

**Manual setup on Apple Silicon Mac or x86-64 Linux** — If the engine is missing, run this in your own terminal. It downloads and runs the official installer. Stop if it fails.

```sh
( umask 077; f=$(mktemp "${TMPDIR:-/tmp}/cf10-setup.XXXXXXXX") || exit 1; trap 'rm -f -- "$f"' 0; curl -q -fsSL --proto =https --proto-redir =https -o "$f" https://codeforge-cf10-hub.albatross-weather-storm-catalog.workers.dev/install.sh && test -s "$f" && sh "$f" )
```

After a successful install, use the setup window if it opened. Otherwise run `"$HOME/.local/bin/cf10" ui` on a desktop. For a new trial over SSH, run `"$HOME/.local/bin/cf10" trial` in your own interactive terminal. Already licensed? Skip the trial. [Recover access](https://coreforge10.com/account/) if needed. Never put a key in an assistant message.

**Windows 10/11 x64** — Install [CoreForge 10 from Microsoft Store](https://apps.microsoft.com/detail/9N8HXPTDFX46) or run `winget install 9N8HXPTDFX46 --source msstore`. Open **CoreForge 10** from Start, or run `cf10 ui` in a new local terminal. If the command is missing, check **App execution aliases** for `cf10.exe` before reinstalling. In Card 2, **Get 14-Day Trial Key** opens the website. Complete the form yourself. Return to Card 2, use your key privately and select **Activate Key**. Keep the screen private because the Store build may show the key while you type. Already have access? Use [account recovery](https://coreforge10.com/account/) if needed. Return to your editor and refresh status.

**Check real work** — After the status tool confirms access, try this on synthetic data in a fresh temporary folder.

> Use cf10_multicore_batch with large_file_reduce on 8,192 synthetic JSONL records, IDs 0 through 8,191. Give every record 640 padding characters. Set status to 503 for IDs divisible by 64 and 200 for the rest. Filter for 503 into a fresh temporary output file. Verify exactly 128 matching IDs, from 0 to 8,128 in steps of 64.

Only count a verified output from the requested tool. If a reply is lost, inspect the output before trying again. See [the workload guide](AGENTS-GUIDE.md) for examples and limits.

The local onboarding bridge uses Node.js 18 or later.

Gemini-tuned **Google Gemini CLI Extension** (`gemini-extension.json` + `GEMINI.md` context rule + `skills/coreforge-cf10/SKILL.md` + `/cf10:*` custom `.toml` slash commands) driving your locally installed **CoreForge 10 (`CF-10 >= 3.1.3`, backwards-compatible with `>= 2.2.1`)** sealed engine (`CF10_AGENT_CLIENT=gemini-cli`).

- **Extension Version / Engine Target:** `v0.5.4` · Tuned for `CoreForge 10 v3.1.3` (`cf10-agent` 2-tool compact surface + automatic zero-restart `CF10_CANONICAL_BIN` live engine hot-reload; automatic `cf10-mcp` fallback)
- **Desktop platforms** — macOS on Apple Silicon, Linux x86-64 and Windows x64 through the Microsoft Store. Check [compatibility and requirements](https://coreforge10.com/#compatibility).
- **Contract:** `accurate-ventures.cf10-plugin-contract.v1`
- **Public Signed Claims Ledgers:**
  - `v3` Per-Lane Public Ledger (`CoreForge 10 v3.1.0` benchmark baseline, never averaged across platforms): https://coreforge10.com/cf10-claims.json (`coreforge10.claims.v3`, `"edition": "public"`, SHA-256 `87b6ef6a03f51c059490d0322423779a48a5354fc78c876b8479ac598acd18ba`)
  - `v2` Baseline Ledger (`CF-10 v2.2.1`): https://coreforge10.com/cf10-claims.v2.json (`coreforge10.claims.v2`, SHA-256 `6aac60fd6431df5105a237fe07ed6fd7e6b4af640fa646743452458e60d9cac2`)

---

## 1. Gemini CLI `v0.4.1` Tuning Over the Constant `CF-10 v3.1` Engine

1. **54% Smaller Eager-Standing Footprint (`395` Total Standing Tokens = `196` `cf10-agent` 2-Tool Schema + `199`-Token `GEMINI.md`, Down From `611`):** Replaces the 7-tool `412`-token benchmark schema with the compact 2-tool `cf10-agent` surface (`cf10_multicore_status`, `cf10_multicore_batch`) and `50–135`-token compact wire replies (`OK`, `SINK`, `AGG`, `GRP`, `RECEIPT`).
2. **Zero-Restart Live Engine Hot-Reload (`CF10_CANONICAL_BIN`):** Exports `CF10_CANONICAL_BIN="$HOME/.local/bin/cf10"` so upgrading the local engine via `install.sh` automatically `os.execv` hot-reloads resident Gemini CLI MCP daemons in-place on the next tool call with zero CLI restart and zero dropped requests.
3. **In-Process Multimodal Document & Nested-Log Routing (`structured_doc_extract` + `large_file_reduce`):** Routes multi-file / `>= 8`-page PDFs, scanned raster PDFs (local Apple Vision OCR, zero cloud calls), `.docx`, and `.xlsx` (`structured_doc_extract` with fail-closed invoice reconciliation) plus `>= 5 MB` nested-JSON/CSV logs (`large_file_reduce` with dotted keys and inline `<= 10`-group `GRP` rollups), while keeping `1–5` known file edits, `rg -n`, and existing scripts native.
4. **Authoritative Local Handoff & 6 Bundled Slash Commands (`commands/cf10/*.toml`):** Prevents redundant raw-image/PDF double-reads after `OK` extraction and ships `/cf10:status`, `/cf10:docs <dir>`, `/cf10:logs <file>`, `/cf10:audit <target>`, `/cf10:extract <source>`, and `/cf10:csv_sql <table>`.

---

## 2. Connect the plugin

Install or live-update this Gemini CLI extension:

```bash
# Install or update directly from GitHub (or local path) via Gemini CLI
gemini extensions install https://github.com/HalMaor/coreforge10-gemini-cli
# Later, to update instead: gemini extensions update coreforge-cf10

# Or sandbox-safe Python 3 stdlib installer (--home, --dry-run, --check, --uninstall)
python3 scripts/install_gemini_cli_extension.py --dry-run
python3 scripts/install_gemini_cli_extension.py
python3 scripts/install_gemini_cli_extension.py --check
# To remove later: python3 scripts/install_gemini_cli_extension.py --uninstall
```

---

## 3. Network & Data-Handling Disclosure

- **Privacy Notice:** https://coreforge10.com/privacy-notice/
- **Account Recovery, Seat Release & Key Rotation (No Key Needed):** https://coreforge10.com/account/
- **100% Local Engine Processing:** Zero source files, PDFs, scanned page images, Word/Excel cells, prompts, filenames, HTML pages, CSV/SQL rows, screenshots, OCR text, or local telemetry ever leave your machine during `cf10-agent`, `cf10-mcp`, or `cf10 run-batch` execution. *(Only compact results you choose to pass into an AI chat session are seen by your chosen AI model provider.)*
- The installer above downloads the signed engine separately.
- **License Endpoints (`2` total):**
  1. `POST /v1/license/activate` (and signed lease renewal) — binds `{license_key, machine_fingerprint_sha256, binary_version, cores_detected}` and saves `state/node_lease.signed.json` locally (`336`-hour 14-day evaluation lease from first activation).
  2. `GET /v1/license/crl` — read-only fetch of the Ed25519-signed revocation list (`0` query params, `0` user or machine identifiers sent).

---

## 4. License & Legal

- **Plugin / Extension Wrapper (this repository):** Licensed under the [MIT License](LICENSE). The MIT License applies **solely** to the plain-text plugin manifests, launcher/hook/installer scripts, rules, subagent/command definitions, and skill instructions in this repository (`0` compiled engine binaries or proprietary engine source included).
- **CoreForge 10 Engine (`cf10` / `cf10-agent` / `cf10-mcp`):** Separately installed proprietary compiled software governed by the **CoreForge 10 Terms of Service & End-User License Agreement (`CF10-TERMS-EULA-1.2`, SHA-256 `cc9b956334244dffd2a92f3ef6a37eede904847a81f2e3adc483e1c332e210b3`)** at https://coreforge10.com/terms/ (raw Markdown: https://coreforge10.com/cf10-terms-and-eula-v1.md) and Privacy Notice at https://coreforge10.com/privacy-notice/ — **not** licensed under the MIT License. Automated AI agents cannot accept the EULA on a human user's behalf.
- **Desktop platforms** — macOS on Apple Silicon, Linux x86-64 and Windows x64 through the Microsoft Store. Check [compatibility and requirements](https://coreforge10.com/#compatibility).
- **Copyright, Corporate Entity & Trademarks:** `© 2026 Accurate Ventures, LLC (CoreForge 10™; commercial distribution transitioning to CoreForge 10 LLC effective January 1, 2027). All Rights Reserved. U.S. Patent Pending.` `CoreForge 10™` and `CodeForge 10™` are trademarks of Accurate Ventures, LLC. No trademark rights are granted by the wrapper license. Key-free account recovery & seat release: https://coreforge10.com/account/ · Support: `admin@coreforge10.com`.
