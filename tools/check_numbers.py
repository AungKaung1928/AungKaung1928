#!/usr/bin/env python3
"""Every measured number this README states for a project must appear in the linked repos' own READMEs,
verbatim or as a rounding of a more precise number there (0.911 for 0.9107)
(their default branch is the source of truth). Prints the numbers a repo README no longer carries; exit 1 if any.
usage: python3 tools/check_numbers.py [README.md]   (GH_TOKEN in the environment raises the API rate limit)"""
import base64
from decimal import ROUND_HALF_UP, Decimal
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

HDR = {"Authorization": "Bearer " + os.environ["GH_TOKEN"]} if os.environ.get("GH_TOKEN") else {}  # 60 requests/h without


def readme_of(repo):
    req = urllib.request.Request(f"https://api.github.com/repos/{repo}/readme", headers=HDR)
    return norm(base64.b64decode(json.loads(urllib.request.urlopen(req, timeout=20).read())["content"]).decode("utf-8"))


num = re.compile(r"(?<![\w.])\d+(?:\.\d+)?")
unsigned = re.compile(r"(?<![\w.\-])\d+(?:\.\d+)?")  # norm() turns U+2212 into -


def norm(text):
    text = re.sub(r"(?<=\d),(?=\d{3}(?!\d))", "", text.replace("−", "-"))  # 6,275 -> 6275, keep "0.2, 100"
    return re.sub(r"(?<![\d.])(\d{1,3})[ \u00a0\u2009\u202f](?=\d{3}(?![\d.]))", r"\1", text)  # 62 144 -> 62144, not 0.07 100


def found(n, src):
    """n appears verbatim, or is a stated rounding of a more precise source number (0.911 <- 0.9107)."""
    if re.search(rf"(?<![\d.]){re.escape(n)}(?!\.?\d)", src):
        return True
    if "." not in n:  # whole numbers (counts, 6275) must match exactly
        return False
    places = len(n.partition(".")[2])
    q = Decimal(1).scaleb(-places)
    return any(len(x.partition(".")[2]) > places and Decimal(x).quantize(q, ROUND_HALF_UP) == Decimal(n)
               for x in unsigned.findall(src))


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "README.md")
    readme = path.read_text(encoding="utf-8").split("\n### Stack")[0]
    total = missing = 0
    for block in re.split(r"\n(?=\*\*\[|- \*\*\[|\| \*\*\[)", readme):  # list items or table rows
        block = block.split("\n### ")[0]  # the last entry of a section must not absorb the next section (PR links carry numbers)
        m = re.match(r"(?:- |\| )?\*\*\[([\w.-]+)\]\(https://github.com/[\w.-]+/[\w.-]+\)", block)
        if not m:
            continue
        head = block.split("\n")[0]  # an entry may link several repos (so-arm100 family): their READMEs together are the source
        repos = re.findall(r"\]\(https://github.com/([\w.-]+/[\w.-]+)\)", head)
        nums = sorted({n for n in num.findall(norm(block)) if re.search(r"\d\.\d|\d{3}", n)})
        try:
            src = " ".join(readme_of(r) for r in repos)
        except Exception as e:  # noqa: BLE001
            print(f"{m.group(1)}: README not fetched ({e})"); missing += 1; continue
        gone = [n for n in nums if not found(n, src)]
        total += len(nums); missing += len(gone)
        print(f"{m.group(1)}: {len(nums)} numbers, not in repo README: {gone}")
    print(f"profile numbers checked: {total}, missing from repo READMEs: {missing}")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
