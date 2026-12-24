**English | [Русский](JOURNAL.ru.md)**

[← Journal documents](../README.md) · [Guide index](README.md)

# The journal and this hub

## What the journal is

ASRP.science is the own journal of Advanced Scientific Research Projects LLC (ASRP). ASRP publishes its own research there, so the journal is **self-published**. This repository holds no record of peer review: no reviewer, editor, review report, submission date or acceptance date.

| Question | Answer | Where it comes from |
|---|---|---|
| <!-- claim:s-jrn-doi-prefix -->Publisher | Advanced Scientific Research Projects LLC, DOI prefix <!--n:doi_prefix-->10.66082<!--/n--> | Crossref, checked 2026-12-22<!-- /claim:s-jrn-doi-prefix --> |
| Other organisations | an organisation named in an article is that article's statement; it does not establish corporate control or ownership of patent rights | hub note |
| <!-- claim:s-jrn-crossref-dataset -->Record type in Crossref | `dataset`, container "ASRP Science" | Crossref, checked 2026-12-22<!-- /claim:s-jrn-crossref-dataset --> |
| <!-- claim:s-jrn-no-issn -->ISSN | none recorded | Crossref, checked 2026-12-22<!-- /claim:s-jrn-no-issn --> |
| Peer review | not documented | no record in this repository |
| Name on the article pages | ASRP Journal of Ontology & Complex Systems | asrp.science, checked 2026-07-19 |

A DOI identifies a work. It does not say that the work was reviewed or that its result is right.

## What the hub holds

The hub keeps <!--n:articles-->3<!--/n--> articles, <!--n:full_text-->2<!--/n--> of them as full Markdown text in English and Russian. Article 002 has a Markdown abstract in both languages and a <!--n:pdf_002_pages-->34<!--/n-->-page Russian PDF. There are <!--n:pdfs-->3<!--/n--> PDFs in total. Draft entries of the journal database are not published here.

The PDFs of article 003 are on its [article page](https://asrp.science/en/articles/hyperbolic-field-chrono-regulatory-effects), not here.

Each folder `documents/<slug>/` contains:

- `README.md` and `README.ru.md`: the article card;
- `content.en.md` and `content.ru.md`: the text, or the abstract where the card says so;
- `metadata.yaml`: DOI, dates and disclosures;
- `pdf/` and `images/`: the original PDF files and figures, where they are kept here.

## DOI rule

A DOI is written here only after it has been compared with the Crossref record (`api.crossref.org/works/<doi>`). The DOI is the key of an article; issue numbers are not reliable (see [Open questions](OPEN.md)).

## Dates

<!-- visual:timeline -->
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="../guide/assets/timeline-mobile-light.en.svg">
<source media="(max-width: 600px)" srcset="../guide/assets/timeline-mobile-dark.en.svg">
<source media="(prefers-color-scheme: light)" srcset="../guide/assets/timeline-light.en.svg">
<img src="../guide/assets/timeline-dark.en.svg" width="100%" alt="Dates of the three articles from 2025-09-13 to 2026-07-19">
</picture>
<!-- /visual -->

The dates of one article do not always agree: article 001 prints 2025 in its header and is dated 2026 in the journal database.
