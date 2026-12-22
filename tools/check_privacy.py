#!/usr/bin/env python3
"""Stop private or operational data from entering the hub; also stop words the hub must not use about its articles.

    python3 tools/check_privacy.py     # exit 1 on any hit

Scans every tracked or new text file, and the metadata of every PDF for local paths. Article texts are the authors'
words, so the wording rule covers only the hub's own pages.
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SELF = {"tools/check_privacy.py", "tests/test_hub.py"}
MAIL_OK = {"info@asrp.tech"}
RULES = {
    "local path": re.compile(r"/Users/|/home/\w+/|[A-Z]:\\\\?Users"),
    "database or server detail": re.compile(r"data/raw|\bscp\b|\.prod\b|prod(?:uction)? (?:DB|database|Postgres)|documents_content|storage/uploadFile|SQL UPDATE", re.I),
    "secret": re.compile(r"gh[pousr]_\w{20}|sk-[\w-]{20}|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY"),
    "private finding id": re.compile(r"\b(?:inspira-x|hyperbolic-(?:platform|daat-crystal|emitter-programs)|banchenko-dream-research|gms|asrp-drift|global-forecasting-system):[fptc]-"),
}
PUBLIC_CLAIMS = {  # the Research Hub claims whose members are all public; every other claim id is private
    "c-blind-llm-panels-near-chance-on-field-images",
    "c-blind-llm-pick-above-chance-not-evidence-without-randomised-cues",
    "c-blinded-llm-scoring-position-and-orientation-confound",
    "c-nominal-p-values-in-pilots-are-uncorrected-or-descriptive",
    "c-percipient-sessions-lack-blinding-and-baseline",
    "c-preregistration-did-not-fix-analysis-before-data",
    "c-smartphone-photo-capture-not-standardised",
    "c-unblinded-llm-image-analysis-label-primed",
}
BARE_CLAIM = re.compile(r"(?<![\w-])c-[a-z0-9]+(?:-[a-z0-9]+){2,}")
OWN_CLAIMS = set(re.findall(r"^- id: (c-[a-z0-9-]+)", (ROOT / "knowledge/claims.yaml").read_text(encoding="utf-8"), re.M))
HUB_CLAIM = re.compile(r"research-hub[:`\s]+(c-[a-z0-9-]+)")
MAIL = re.compile(r"[\w.+-]+@[\w-]+\.[a-z]{2,}", re.I)
COMPANY_ID = re.compile(r"\b\d{12}\b")
ARTICLE = re.compile(r"^documents/[^/]+/content\.|^knowledge/(?:files|findings|sources)")
OWN = re.compile(r"^(?:README|guide/|documents/README|documents/[^/]+/README|llms\.txt|metadata\.yaml|data/|CITATION)")
CLAIM = re.compile(r"clinically (?:proven|confirmed)|клинически (?:доказан|подтвержд)|(?<!not )(?<!or its articles )peer-reviewed|(?<!не )рецензируем(?:ый|ого|ом) журнал", re.I)


def main():
    files = subprocess.run(["git", "ls-files", "-co", "--exclude-standard", "-z"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.split("\0")
    hits, n = [], 0
    for rel in filter(None, files):
        p = ROOT / rel
        if rel in SELF or not p.is_file():
            continue
        n += 1
        raw = p.read_bytes()
        if p.suffix in {".pdf", ".png", ".jpg"}:
            if re.search(rb"/Users/|/home/\w+/|[A-Z]:\\Users", raw):
                hits.append(f"{rel}: local path in file metadata")
            continue
        for i, ln in enumerate(raw.decode("utf-8").splitlines(), 1):
            found = [k for k, rx in RULES.items() if rx.search(ln)]
            found += ["e-mail"] if any(m.lower() not in MAIL_OK for m in MAIL.findall(ln)) else []
            found += ["private Research Hub claim id"] if any(c not in PUBLIC_CLAIMS for c in HUB_CLAIM.findall(ln)) or any(c not in PUBLIC_CLAIMS | OWN_CLAIMS for c in BARE_CLAIM.findall(ln)) else []
            if not ARTICLE.match(rel):
                found += ["12-digit number"] if COMPANY_ID.search(ln) else []
            if OWN.match(rel) and CLAIM.search(ln):
                found.append("forbidden wording")
            hits += [f"{rel}:{i}: {k}" for k in found]
    print(*hits, sep="\n", end="\n" if hits else "")
    print(f"check_privacy: {n} files, {len(hits)} hit(s)")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
