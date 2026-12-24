"""Check new supplier invoices automatically.

Looks in the invoices folder. If a bill was added or changed since the last
successful check, it runs the /checkinvoices routine with Claude Code, then
confirms that every invoice really got a report.

Nothing is paid or sent. Run by hand with:  python auto_check.py
"""
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INVOICES = ROOT / "invoices"
REPORTS = ROOT / "reports"
WORK = ROOT / ".autocheck"  # private to this computer, not uploaded to GitHub
STATE = WORK / "state.json"
LOCK = WORK / "running.lock"
LOG = WORK / "log.txt"
TIMEOUT = 15 * 60  # seconds


def log(message):
    line = f"{datetime.now():%Y-%m-%d %H:%M:%S}  {message}"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")
    if sys.stdout:  # there is no console when Windows runs this on a schedule
        print(line)


def find_claude():
    found = shutil.which("claude")
    if found:
        return found
    pattern = "anthropic.claude-code-*/resources/native-binary/claude.exe"
    copies = list((Path.home() / ".vscode" / "extensions").glob(pattern))
    if not copies:
        raise RuntimeError("Claude Code was not found on this computer")
    return str(max(copies, key=lambda p: p.stat().st_mtime))


def invoice_files():
    return sorted(p for p in INVOICES.iterdir() if p.suffix.lower() in (".txt", ".pdf"))


def fingerprint(files):
    """A hash of every input, so a new or edited file is noticed."""
    inputs = [*files, ROOT / "purchase_orders.csv"]
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs}


def run_routine():
    command = [
        find_claude(), "-p", "/checkinvoices",
        # Invoices come from outside, so Claude gets no way to run commands,
        # use the internet or reach connected accounts, and can only write reports.
        "--tools", "Read,Glob,Grep,Write,Edit,Skill",
        "--allowedTools", "Skill(checkinvoices)", "Edit(./reports/**)",
        "--permission-mode", "manual",
        "--strict-mcp-config",
    ]
    return subprocess.run(
        command, cwd=ROOT, stdin=subprocess.DEVNULL, capture_output=True,
        text=True, encoding="utf-8", errors="replace", timeout=TIMEOUT,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )


def read_decision(invoice, started):
    """The decision in this invoice's report, or None if there is no fresh report."""
    report = REPORTS / f"{invoice.stem}_report.md"
    if not report.exists() or report.stat().st_mtime < started:
        return None
    text = report.read_text(encoding="utf-8")
    match = re.search(r"^## Decision\s+\W*(Approve|Query with supplier)", text, re.M)
    return match.group(1) if match else None


def check():
    files = invoice_files()
    names = [p.stem.lower() for p in files]
    clashes = sorted({n for n in names if names.count(n) > 1})
    if clashes:
        log(f"STOPPED: two invoices share the name {', '.join(clashes)}. Rename one.")
        return 1

    before = json.loads(STATE.read_text(encoding="utf-8")) if STATE.exists() else {}
    now = fingerprint(files)
    if not files or now == before:
        log("Nothing new to check.")
        return 0

    new = [p.name for p in files if now[p.name] != before.get(p.name)]
    log(f"Checking {len(files)} invoices. New or changed: {', '.join(new) or 'orders or removed files'}")
    started = time.time() - 2
    result = run_routine()

    decisions = {p.name: read_decision(p, started) for p in files}
    missing = [name for name, decision in decisions.items() if decision is None]
    summary = REPORTS / "summary.md"
    if not summary.exists() or summary.stat().st_mtime < started:
        missing.append("summary.md")
    if result.returncode != 0 or missing:
        log(f"FAILED, will try again next time. No fresh report for: {', '.join(missing) or 'none'}")
        log(f"Claude said: {(result.stdout + result.stderr).strip()[-600:]}")
        return 1

    STATE.write_text(json.dumps(now, indent=2), encoding="utf-8")
    approved = sum(d == "Approve" for d in decisions.values())
    log(f"Done. {approved} to approve, {len(files) - approved} to query. Read reports/summary.md")
    return 0


def main():
    WORK.mkdir(exist_ok=True)
    if LOCK.exists() and time.time() - LOCK.stat().st_mtime > 2 * TIMEOUT:
        LOCK.unlink()  # left behind by a run that was cut off
    try:
        os.close(os.open(LOCK, os.O_CREAT | os.O_EXCL))
    except FileExistsError:
        log("Another check is still running.")
        return 0
    try:
        return check()
    except Exception as error:
        log(f"FAILED, will try again next time. {type(error).__name__}: {error}")
        return 1
    finally:
        LOCK.unlink(missing_ok=True)


if __name__ == "__main__":
    sys.exit(main())
