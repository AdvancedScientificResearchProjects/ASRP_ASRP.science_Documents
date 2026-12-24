# AGENTS.md — ASRP_ASRP.science_Documents

Entry point for any agent or person who opens this repository. It holds the articles of ASRP.science, a
**self-published** journal; **peer review is not documented**.

## Reading

- Start with [README.md](README.md) or [llms.txt](llms.txt). [metadata.yaml](metadata.yaml) wins when texts disagree.
- Quote an article together with its caveat (`articles[].caveat` in `metadata.yaml`).
- Never write "peer-reviewed", "proven" or "clinically validated" about these articles. Inspira-X is not a medical device.
- Patent items are applications, not granted patents.
- In `knowledge/`, *documented* (stored as `proven`) means that the document really says the sentence, not that the sentence is true.

## Changing

1. Edit `metadata.yaml` or the prose in `guide/`. README files, `documents/**/README*`, `llms.txt`, `CITATION.cff` and
   `data/journal.jsonld` are generated: never edit them by hand.
2. Do not change the article texts, PDFs or figures. One hub note above the abstract, marked as such, is allowed, and so are invisible claim marks (`<!-- claim:id -->`): keep them around their sentence; `knowledge/grounds.yaml` holds the hash of the marked text. Record an error in `guide/OPEN.md` and `guide/OPEN.ru.md` instead.
3. Change the English and the Russian page together.
4. Compare a DOI with Crossref before writing it.
5. Run the checks:

```bash
pip install -r tools/requirements.txt
python3 tools/build_visuals.py && python3 tools/build_pages.py
python3 -m unittest discover -s tests
python3 tools/grounds.py check .   # what the statements rest on; needs network access to the public ASRP repositories
```

## What must not enter

Database exports, server details, local paths, drafts of unpublished articles, personal data, contents of private
studies, secrets. In doubt, leave it out and ask the owner ([SECURITY.md](SECURITY.md)).
