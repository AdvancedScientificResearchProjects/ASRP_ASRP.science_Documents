#!/usr/bin/env python3
"""Every number on the guide pages is computed here, from the repository itself.

    python3 tools/facts.py            # print all facts

tools/build_pages.py writes them into guide/*.md (markers `<!--n:key-->value<!--/n-->`) and uses them in the
generated pages. The build fails if a sentence or table they are read from has changed. Needs PyYAML.
"""
import glob
import os
import re

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARTICLES = [("inspira-x", "001"), ("reincarnation-interdisciplinary-research", "002"),
            ("chrono-regulatory-hyperbolic-field", "003")]


def p(*a):
    return os.path.join(ROOT, *a)


def read(rel):
    """File text without the invisible claim marks (`<!-- claim:id -->`, knowledge/grounds.yaml): they are not content."""
    return re.sub(r"<!-- /?claim:[^\s>]+ -->", "", open(p(rel), encoding="utf-8").read())


def must(pattern, text, what, flags=0):
    m = re.search(pattern, text, flags)
    if not m:
        raise SystemExit("facts.py: cannot find %s (pattern %r) - the source changed" % (what, pattern))
    return m


def md_table(text, header_start):
    """Rows (list of cell lists) of the first Markdown table whose header line starts with `header_start`."""
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.startswith(header_start):
            rows = []
            for r in lines[i + 2:]:
                if not r.startswith("|"):
                    break
                rows.append([c.strip() for c in r.strip().strip("|").split("|")])
            return rows
    raise SystemExit("facts.py: table %r not found" % header_start)


def num(s):
    m = re.search(r"[-+–−]?\d+(?:\.\d+)?", s.replace("–", "-").replace("−", "-"))
    return float(m.group(0)) if m else None


def table_check(rows, pre_col, post_col, pct_col, tol=0.5):
    """Recompute the percentage change of each row from its own pre/post values; returns (rows_checked, mismatches)."""
    checked, bad = 0, []
    for r in rows:
        pre, post, pct = num(r[pre_col]), num(r[post_col]), num(r[pct_col])
        if None in (pre, post, pct) or "–" in r[post_col] or not re.search(r"\d\s*$|%", r[pct_col]):
            continue
        checked += 1
        calc = (post - pre) / pre * 100
        if abs(abs(calc) - abs(pct)) > tol:
            bad.append((r[0], calc, pct))
    return checked, bad


def facts():
    meta = yaml.safe_load(read("metadata.yaml"))
    arts = meta["articles"]
    f = {"as_of": str(meta["hub"]["as_of"]), "doi_prefix": meta["journal"]["doi_prefix"]}
    folders = sorted(os.path.basename(d) for d in glob.glob(p("documents", "*")) if os.path.isdir(d))
    if folders != sorted(a["slug"] for a in arts):
        raise SystemExit("facts.py: documents/ folders and metadata.yaml articles differ: %s" % folders)
    f["articles"] = str(len(arts))
    f["dois"] = str(len({a["doi"] for a in arts}))
    f["full_text"] = str(sum(a["markdown"]["en"] == "full text" for a in arts))
    pdfs = glob.glob(p("documents", "*", "pdf", "*.pdf"))
    f["pdfs"] = str(len(pdfs))
    f["pdf_002_pages"] = str(next(a["pdf_pages"] for a in arts if a["number"] == "002"))
    figs = glob.glob(p("documents", "chrono-regulatory-hyperbolic-field", "images", "figures", "*.png"))
    f["figures"] = str(len(figs))
    k = yaml.safe_load(read("knowledge/manifest.yaml"))["counts"]
    f["k_findings"], f["k_sources"], f["k_core"], f["k_documents"] = (str(k[x]) for x in ("findings", "sources", "core", "documents"))
    f["k_claims"] = str(len(yaml.safe_load(read("knowledge/claims.yaml"))["claims"]))

    for folder, no in ARTICLES:
        en = read("documents/%s/content.en.md" % folder)
        f["a%s_lines" % no] = str(len(en.rstrip("\n").split("\n")))
        f["a%s_h2" % no] = str(len(re.findall(r"^## ", en, re.M)))
        byline = must(r"^\*\*Authors:\*\* (.*)$", en, "byline %s" % no, re.M).group(1)
        f["a%s_authors" % no] = str(len(re.findall(r"\(\d{4}-\d{4}-\d{4}-\d{3}[\dX]\)", byline)))
        refs = en.split("\n## References")[1] if "\n## References" in en else ""
        f["a%s_refs" % no] = str(len(re.findall(r"^(?:\[\d+\]|\d+\.) ", refs, re.M)))
    bylines = [set(re.findall(r"\((\d{4}-\d{4}-\d{4}-\d{3}[\dX])\)", must(r"^\*\*Authors:\*\* (.*)$", read("documents/%s/content.en.md" % a), "byline", re.M).group(1))) for a, _ in ARTICLES]
    f["authors_shared"] = str(len(set.intersection(*bylines)))
    f["a003_self_refs"] = str(len(re.findall(r"^\[\d+\] ASRP\.", read("documents/chrono-regulatory-hyperbolic-field/content.en.md"), re.M)))
    f["a001_n"] = must(r"total sample \(N=(\d+)\)", read("documents/inspira-x/content.en.md"), "001 N").group(1)

    # Article 001: recompute the percentage columns from the tables' own pre/post values
    en = read("documents/inspira-x/content.en.md")
    t1 = md_table(en, "| Parameter | Pre (M±SD)")
    t2 = md_table(en, "| Parameter | Pre | Post | ∆ | % Change |")
    sec3 = en.split("### 3.3")[1]
    t3 = md_table("### 3.3" + sec3, "| Parameter | Pre | Post | ∆ | % Change |")
    c1, b1 = table_check([[r[0], r[1].split("±")[0], r[2].split("±")[0], r[3]] for r in t1], 1, 2, 3)
    c2, b2 = table_check(t2, 1, 2, 4)
    c3, b3 = table_check(t3, 1, 2, 4)
    f["t1_checked"], f["t1_bad"] = str(c1), str(len(b1))
    f["t2_checked"], f["t2_bad"] = str(c2), str(len(b2))
    f["t3_checked"], f["t3_bad"] = str(c3), str(len(b3))
    f["tables_checked"] = str(c1 + c2 + c3)
    f["tables_bad"] = str(len(b1) + len(b2) + len(b3))
    bad3 = {x[0]: x for x in b3}
    bad2 = {x[0]: x for x in b2}
    f["t3_rr_calc"] = "%.1f" % abs(bad3["RR, breaths/min"][1])
    f["t3_rr_stated"] = "%.2f" % bad3["RR, breaths/min"][2]
    f["t2_qol_calc"] = "%.1f" % abs(bad2["QoL (0–100)"][1])
    f["t2_qol_stated"] = "%.2f" % bad2["QoL (0–100)"][2]
    f["t3_qol_calc"] = "%.1f" % abs(bad3["QoL"][1])
    f["t3_qol_stated"] = "%.2f" % bad3["QoL"][2]
    f["t3_hr_calc"], f["t3_hr_stated"] = "%.1f" % abs(bad3["HR, bpm"][1]), "%.2f" % bad3["HR, bpm"][2]
    f["t3_fev_calc"], f["t3_fev_stated"] = "%.1f" % abs(bad3["FEV1, %"][1]), "%.2f" % bad3["FEV1, %"][2]
    f["t1_rr_stated"] = must(r"\| RR, breaths/min \| 16\.6 ± 3\.2 \| 12\.5 ± 2\.6 \| -([\d.]+) \|", en, "table 1 RR").group(1)
    f["t1_rr_text"] = must(r"Respiratory Rate \(RR\) by more than (\d+)%", en, "text RR").group(1)
    f["cmp_rows"] = str(len(md_table(en, "| Mode | SpO₂")))

    return f


if __name__ == "__main__":
    for k, v in facts().items():
        print("%-24s %s" % (k, v))
