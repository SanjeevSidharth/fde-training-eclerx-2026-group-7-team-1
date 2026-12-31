"""Look for secrets and real-looking personal data in the files Git would commit.

uv run python scripts/secret_scan.py
"""

import re
import subprocess
import sys

from common import ROOT

PATTERNS = {
    "AWS access key": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "AWS secret key": re.compile(r"aws_secret_access_key\s*[=:]\s*['\"]?[A-Za-z0-9/+=]{40}", re.I),
    "private key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{40,}\b"),
    "AWS account ID in an ARN": re.compile(r"arn:aws[\w-]*:[\w-]*:[\w-]*:(?!123456789012)\d{12}:"),
    "password": re.compile(r"\b(?:password|passwd|api_key|secret)\s*[=:]\s*['\"][^'\"\s]{8,}['\"]", re.I),
    "email address": re.compile(r"\b[\w.+-]+@(?![\w.-]*\.example\b)[\w-]+\.[a-z]{2,}\b", re.I),
}
SKIP = {".png", ".jpg", ".pptx", ".lock"}


def files():
    """Tracked files plus new files that are not ignored; before `git init`, every file except tool folders."""
    try:
        out = subprocess.run(
            ["git", "ls-files", "-co", "--exclude-standard"], cwd=ROOT, capture_output=True, text=True, check=True
        ).stdout
        names = [ROOT / n for n in out.splitlines()]
    except (OSError, subprocess.CalledProcessError):
        names = [p for p in ROOT.rglob("*") if not {".venv", "node_modules", "dist", ".git"} & set(p.parts)]
    return [p for p in names if p.is_file() and p.suffix not in SKIP and p.name != "package-lock.json"]


def scan_text(text):
    return [name for name, pattern in PATTERNS.items() if pattern.search(text)]


def main():
    found = []
    checked = files()
    for path in checked:
        for name in scan_text(path.read_text(encoding="utf-8", errors="ignore")):
            found.append(f"{path.relative_to(ROOT)}: {name}")
    print("\n".join(found) or f"No secrets found in {len(checked)} files.")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
