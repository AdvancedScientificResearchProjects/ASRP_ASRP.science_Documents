# Knowledge corner — asrp.science journal documents

This folder holds the machine-readable knowledge of this repository under the ASRP knowledge standard 1.2 (content hub; `rules/knowledge-standard.md` §13 in ASRP_All_Memory). It covers the journal's three articles under `documents/` (Inspira-X, chrono-regulatory hyperbolic field, reincarnation). The texts stay the canon. This folder records what each text claims, what data or method it shows, what it cites, how it describes its own review and publication status, and how it links to ASRP research.

Inspira-X is not a medical device. No article here is a clinical validation, and nothing here is medical advice.

## Contents

| | |
|---|---|
| Document records (`documents/`) | 3: 2 research reports, 1 hypothesis essay |
| Findings (`findings/`, one file per extraction batch) | 730 (33 core, 697 raw) |
| Record status | 323 documented, 386 stated, 21 open |
| Basis | 392 study-text, 304 own-text, 34 own-data |
| Sources (`sources.yaml`) | 456, merged from 676 written. Resolution: 265 resolved, 141 probable, 50 unresolved |
| Hub claims (`claims.yaml`) | 8: 7 hold as worded, 1 awaits its check |
| Grounds (`grounds.yaml`) | What the statements rest on, with pins to the version read (standard 1.4, §15). `missing` means that no ground was found |
| Runs (`runs/`) | 10 extract, 11 semantic, 1 mechanical |
| Text extracts (`files/`) | Russian PDF text of the reincarnation article, pp. 1-34, with page markers |

`manifest.yaml` holds the counts, the map of merged source ids (`source_aliases`), what was not extracted, and how this corner was assembled. `hub.md` is the map of the whole: what the documents show solidly, what they leave open, and the claims.

Check: `python3 tools/check_knowledge.py .` (add `--corners` to resolve links to the research corners). It gives 0 errors.

## How it was made

1. **Writers** (agents, one batch per group of files: b01-b10, about 71,000 words including PDF duplicates and about 43,000 unique) read each text. For each finding they recorded a verbatim quote with a `path:line` locator, the sources it rests on, and a document record.
2. **Verifiers** (another agent run, never the writer) checked every finding against its quote with a default-reject rule. A finding that failed became `open` and `raw`. The strongest passed findings were promoted to `core`. The 42 Inspira-X findings had no verifier pass in their batch. The assembler checked them separately (40 passed, 2 failed).
3. **Assembly**: a hub-specific pre-merge merged the batch records into one record per document and kept one core set per document. Then `run/assemble.py` merged duplicate sources, applied the mechanical fixes and wrote the runs and the manifest. A privacy sweep followed.
4. **Hub level**: `claims.yaml` and `hub.md` hold the cross-document claims, each checked against its members.

## What *documented* (stored as `proven`) means here

There are two axes. `record_status` says whether the **record** is right. `evidence_level` (E0–E4) says how strong the **claim** is. For `own-text` and `own-data`, *documented* means only that the document really says this, as confirmed by a verifier who did not write the record. It does not mean the claim is true: no finding here is above E1. A retelling (`study-text`), for example the chrono report retelling the ASRP plasma and yeast reports, is never *documented*. The data keeps the value `proven`.

## Locators

- Inspira-X and chrono: `documents/<slug>/content.en.md:<line>`, plus `content.ru.md`, `README.md` and `metadata.yaml`. The PDFs were read to compare them with the Markdown text. Where they match, the findings quote the Markdown text.
- Reincarnation: the full text exists only as a Russian PDF. Its text extracts are in `files/reincarnation-interdisciplinary-research/ru-pp<from>-<to>.txt`. Lines starting `=== PDF page N ===` give the PDF page. Locators reach these files through the document folder (`documents/reincarnation-interdisciplinary-research/../../knowledge/files/…:<line>`), so the checker ties them to the document and checks every quote.

## Known limits

- 21 findings are `open` (the verifier rejected the record). They stay raw, are kept for audit, and no document rests on them.
- The chrono report was extracted four times (EN text, RU text, EN PDF, RU PDF). These findings overlap on purpose. Core is kept only on the EN text of record.
- `guide/` (the hub's own pages about the journal, ethics and evidence) was not extracted. See `manifest.yaml`.
- Patent items are recorded as what a document says, for example "an application under examination, no patent granted". They are never a registry fact.
- Personal data: authors of published works appear as printed bylines. ORCID identifiers were removed from the text extract. There are no e-mails, phone numbers, addresses, prices or contract terms.
- Links to closed ASRP material show only that a link exists, as `target: closed` with a random key.
- On 2026-12-22 the corner was revised for a public hub: findings that quoted only rewritten hub pages were removed (`runs/run-science-documents-hub-public.yaml`).
