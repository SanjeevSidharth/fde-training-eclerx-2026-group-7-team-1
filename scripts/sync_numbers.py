"""Keep the numbers in the hand-written documents equal to the results.

    uv run python scripts/sync_numbers.py          # update the documents
    uv run python scripts/sync_numbers.py --check  # fail if any number is out of date (used in CI)

In the Markdown source, a measured or calculated number is followed by an invisible note that names its source:
    1,448<!--n:baseline.volume.mean-->
GitHub does not show the note. This script reads it and puts the current value in front of it.
"""

import re
import sys

from common import RESULTS, ROOT, read_json, write_text

FILES = {
    "baseline": "baseline",
    "rules": "rule_baseline",
    "cost": "cost_model",
    "value": "value_model",
    "options": "options",
}
NOTE = re.compile(r"[\d.,]*\d<!--n:([\w.]+)-->")


def lookup(path):
    name, *keys = path.split(".")
    node = read_json(RESULTS / f"{FILES[name]}.json")
    for key in keys:
        node = node[int(key)] if isinstance(node, list) else node[key]
    if isinstance(node, bool) or not isinstance(node, int | float):
        raise ValueError(f"{path} is not a number")
    return f"{node:,}"


def documents():
    return [ROOT / "README.md", *sorted((ROOT / "docs").rglob("*.md"))]


def main(check=False):
    stale, count = [], 0
    for path in documents():
        old = path.read_text(encoding="utf-8")
        count += len(NOTE.findall(old))
        new = NOTE.sub(lambda m: f"{lookup(m[1])}<!--n:{m[1]}-->", old)
        if new != old:
            stale.append(str(path.relative_to(ROOT)))
            if not check:
                write_text(path, new)
    print(
        f"{count} linked numbers. " + (f"{'Out of date' if check else 'Updated'}: {stale}" if stale else "All match.")
    )
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv))
