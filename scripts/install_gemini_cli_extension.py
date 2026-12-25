#!/usr/bin/env python3
"""Sandbox-safe installer & uninstaller for the CoreForge 10 Gemini CLI Extension.

Installs `plugins/gemini-cli/` (`gemini-extension.json`, `GEMINI.md`, `skills/coreforge-cf10/SKILL.md`)
into `<home>/.gemini/extensions/coreforge-cf10/` while preserving sibling extensions,
`<home>/.gemini/settings.json`, and user markdown rules byte-for-byte.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

PACKAGE_ROOT = Path(__file__).resolve().parent.parent
RECEIPT_NAME = ".cf10-install-receipt.json"
RULE_BEGIN = "<!-- BEGIN COREFORGE-CF10-INSTRUCTIONS -->"
RULE_END = "<!-- END COREFORGE-CF10-INSTRUCTIONS -->"
BUNDLE_REL_PATHS = (
    "AGENTS-GUIDE.md",
    "server/cf10-mcp-bridge.js",
    "server/cf10_terminal_setup.py",
    "gemini-extension.json",
    "GEMINI.md",
    "README.md",
    "skills/coreforge-cf10/SKILL.md",
    "commands/cf10/status.toml",
    "commands/cf10/docs.toml",
    "commands/cf10/audit.toml",
    "commands/cf10/extract.toml",
    "commands/cf10/logs.toml",
    "commands/cf10/csv_sql.toml",
    "commands/cf10/spatial.toml",
)
COMMAND_NAMES = ("status.toml", "docs.toml", "audit.toml", "extract.toml", "logs.toml", "csv_sql.toml", "spatial.toml")


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sha256_file(path: Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _upsert_managed_markdown(md_path: Path, managed_block: str, *, dry_run: bool) -> dict[str, Any]:
    existed = md_path.is_file()
    prev_bytes = md_path.read_bytes() if existed else b""
    prev_text = prev_bytes.decode("utf-8") if existed else ""
    pat = re.compile(re.escape(RULE_BEGIN) + r".*?" + re.escape(RULE_END) + r"\n?", re.DOTALL)
    if pat.search(prev_text):
        new_text = pat.sub(managed_block, prev_text)
        had_prior_block = True
        sep_added = ""
    else:
        had_prior_block = False
        if not prev_text:
            sep_added = ""
        elif prev_text.endswith("\n\n"):
            sep_added = ""
        elif prev_text.endswith("\n"):
            sep_added = "\n"
        else:
            sep_added = "\n\n"
        new_text = prev_text + sep_added + managed_block
    if not dry_run:
        md_path.parent.mkdir(parents=True, exist_ok=True)
        md_path.write_text(new_text, encoding="utf-8")
    return {
        "path": str(md_path),
        "existed_before": existed,
        "had_prior_block": had_prior_block,
        "sep_added": sep_added,
        "pre_sha256": _sha256_bytes(prev_bytes) if existed else None,
    }


def _remove_managed_markdown(md_path: Path, meta: dict[str, Any] | None, *, dry_run: bool) -> dict[str, Any]:
    if not md_path.is_file():
        return {"path": str(md_path), "action": "absent"}
    text = md_path.read_text(encoding="utf-8")
    sep_added = (meta or {}).get("sep_added") or ""
    existed_before = bool((meta or {}).get("existed_before", True))
    pat = re.compile(re.escape(sep_added) + re.escape(RULE_BEGIN) + r".*?" + re.escape(RULE_END) + r"\n?", re.DOTALL)
    if pat.search(text):
        cleaned = pat.sub("", text, count=1)
    else:
        pat_fallback = re.compile(r"\n?" + re.escape(RULE_BEGIN) + r".*?" + re.escape(RULE_END) + r"\n?", re.DOTALL)
        cleaned = pat_fallback.sub("", text, count=1)
    if not existed_before and not cleaned.strip():
        if not dry_run:
            md_path.unlink()
        return {"path": str(md_path), "action": "deleted_created_file"}
    if not dry_run:
        md_path.write_text(cleaned, encoding="utf-8")
    return {"path": str(md_path), "action": "stripped_managed_block", "post_sha256": _sha256_bytes(cleaned.encode("utf-8"))}


def install_extension(
    *,
    home: Path,
    extension_dir_name: str,
    bin_dir: Path | None,
    with_global_rule: bool,
    dry_run: bool,
) -> dict[str, Any]:
    target_dir = home / ".gemini" / "extensions" / extension_dir_name
    bdir = (bin_dir or (home / ".local" / "bin")).expanduser().resolve()
    mcp_bin = (bdir / "cf10-agent") if (bdir / "cf10-agent").exists() else (bdir / "cf10-mcp")
    files_copied: list[dict[str, str]] = []

    for rel in BUNDLE_REL_PATHS:
        src = PACKAGE_ROOT / rel
        if not src.is_file():
            raise FileNotFoundError(f"Missing package file: {src}")
        dst = target_dir / rel
        if not dry_run:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
        files_copied.append({"rel": rel, "dst": str(dst), "sha256": _sha256_file(src)})

    cmd_dir = home / ".gemini" / "commands" / "cf10"
    commands_installed: list[str] = []
    for cname in COMMAND_NAMES:
        csrc = PACKAGE_ROOT / "commands" / "cf10" / cname
        cdst = cmd_dir / cname
        if not dry_run:
            cdst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(csrc, cdst)
        commands_installed.append(str(cdst))

    global_rule_meta: dict[str, Any] | None = None
    if with_global_rule:
        body = (PACKAGE_ROOT / "GEMINI.md").read_text(encoding="utf-8").strip()
        managed_block = f"{RULE_BEGIN}\n{body}\n{RULE_END}\n"
        global_rule_meta = _upsert_managed_markdown(
            home / ".gemini" / "GEMINI.md",
            managed_block,
            dry_run=dry_run,
        )

    receipt = {
        "schema": "accurate-ventures.cf10-plugin-install-receipt.v1",
        "surface": "gemini-cli",
        "extension_dir": str(target_dir),
        "extension_dir_name": extension_dir_name,
        "expected_mcp_binary": str(mcp_bin),
        "mcp_binary_present_at_install": os.access(mcp_bin, os.X_OK),
        "files": files_copied,
        "commands_dir": str(cmd_dir),
        "commands_installed": commands_installed,
        "global_rule": global_rule_meta,
    }
    if not dry_run:
        (target_dir / RECEIPT_NAME).write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return {"ok": True, "action": "install", "dry_run": dry_run, "receipt": receipt}


def uninstall_extension(*, home: Path, extension_dir_name: str, dry_run: bool) -> dict[str, Any]:
    target_dir = home / ".gemini" / "extensions" / extension_dir_name
    receipt_path = target_dir / RECEIPT_NAME
    receipt: dict[str, Any] = {}
    if receipt_path.is_file():
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
    elif (target_dir / "gemini-extension.json").is_file():
        manifest = json.loads((target_dir / "gemini-extension.json").read_text(encoding="utf-8"))
        if manifest.get("name") != "coreforge-cf10":
            raise RuntimeError(f"Refusing to remove non-CF10 Gemini CLI extension: {target_dir}")
    else:
        return {"ok": True, "action": "uninstall", "dry_run": dry_run, "status": "already_absent", "extension_dir": str(target_dir)}

    rule_rollback = None
    if receipt.get("global_rule") or (home / ".gemini" / "GEMINI.md").is_file():
        rule_rollback = _remove_managed_markdown(
            home / ".gemini" / "GEMINI.md",
            receipt.get("global_rule"),
            dry_run=dry_run,
        )

    cmd_dir = home / ".gemini" / "commands" / "cf10"
    if not dry_run and cmd_dir.is_dir():
        shutil.rmtree(cmd_dir)
        parent_cmds = home / ".gemini" / "commands"
        if parent_cmds.is_dir() and not any(parent_cmds.iterdir()):
            parent_cmds.rmdir()

    if not dry_run and target_dir.exists():
        shutil.rmtree(target_dir)

    return {
        "ok": True,
        "action": "uninstall",
        "dry_run": dry_run,
        "removed_extension_dir": str(target_dir),
        "global_rule_rollback": rule_rollback,
    }


def check_extension(*, home: Path, extension_dir_name: str, bin_dir: Path | None) -> dict[str, Any]:
    target_dir = home / ".gemini" / "extensions" / extension_dir_name
    missing = [rel for rel in BUNDLE_REL_PATHS if not (target_dir / rel).is_file()]
    manifest_ok = False
    mcp_ok = False
    if not missing:
        manifest = json.loads((target_dir / "gemini-extension.json").read_text(encoding="utf-8"))
        manifest_ok = (
            manifest.get("name") == "coreforge-cf10"
            and manifest.get("version") in (
                "0.6.0", "0.6.0-rc.2", "0.6.0-rc.1", "0.5.4", "0.5.3", "0.5.2", "0.5.1", "0.5.0", "0.4.1"
            )
            and manifest.get("contextFileName") == "GEMINI.md"
        )
        srv = (manifest.get("mcpServers") or {}).get("coreforge-cf10") or {}
        args_joined = " ".join(str(a) for a in (srv.get("args") or []))
        mcp_ok = (
            (srv.get("env") or {}).get("CF10_AGENT_CLIENT") == "gemini-cli"
            and "trust" not in srv
            and ("cf10-mcp-bridge.js" in args_joined or "CF10_CANONICAL_BIN" in args_joined)
        )
    bdir = (bin_dir or (home / ".local" / "bin")).expanduser().resolve()
    default_bin = (bdir / "cf10-agent") if (bdir / "cf10-agent").exists() else (bdir / "cf10-mcp")
    mcp_bin = Path(os.environ.get("CF10_MCP_BIN") or default_bin)
    return {
        "ok": (len(missing) == 0) and manifest_ok and mcp_ok,
        "extension_dir": str(target_dir),
        "missing_files": missing,
        "manifest_ok": manifest_ok,
        "mcp_config_ok": mcp_ok,
        "mcp_binary_path": str(mcp_bin),
        "mcp_binary_executable": os.access(mcp_bin, os.X_OK),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="CoreForge 10 Gemini CLI extension installer/uninstaller")
    ap.add_argument("--home", default=str(Path.home()), help="Target HOME directory (use a temp dir for sandbox tests)")
    ap.add_argument("--bin-dir", default=None, help="Directory containing cf10 / cf10-mcp (default: <home>/.local/bin)")
    ap.add_argument("--extension-dir-name", default="coreforge-cf10", help="Install directory name under .gemini/extensions/")
    ap.add_argument("--with-global-rule", action="store_true", help="Also upsert managed rule block into <home>/.gemini/GEMINI.md")
    ap.add_argument("--dry-run", action="store_true", help="Preview actions without writing or deleting files")
    ap.add_argument("--uninstall", action="store_true", help="Remove only package-owned files and managed blocks")
    ap.add_argument("--check", action="store_true", help="Verify installed extension bundle integrity")
    args = ap.parse_args(argv)

    home = Path(args.home).expanduser().resolve()
    bdir = Path(args.bin_dir).expanduser().resolve() if args.bin_dir else None

    if not args.check and not args.uninstall:
        sys.path.insert(0, str(PACKAGE_ROOT / "server"))
        from cf10_terminal_setup import interactive_setup
        interactive_setup(home, disabled=args.dry_run or bdir is not None)
    if args.check:
        res = check_extension(home=home, extension_dir_name=args.extension_dir_name, bin_dir=bdir)
    elif args.uninstall:
        res = uninstall_extension(home=home, extension_dir_name=args.extension_dir_name, dry_run=args.dry_run)
    else:
        res = install_extension(
            home=home,
            extension_dir_name=args.extension_dir_name,
            bin_dir=bdir,
            with_global_rule=args.with_global_rule,
            dry_run=args.dry_run,
        )
    print(json.dumps(res, indent=2))
    return 0 if res.get("ok") else 1


if __name__ == "__main__":
    sys.exit(main())
