**English | [Русский](CHANGELOG.ru.md)**

[← Journal documents](README.md)

# Changelog

## [Unreleased]

### Added
- `knowledge/grounds.yaml` and invisible claim marks in the texts: what the statements of the articles and guides rest on, what limits them and what contradicts them. The wording of the articles is unchanged.

### Changed
- Links from the knowledge corner to other public ASRP repositories are pinned to the version that was read; links to closed material read `closed`.

## [2026.12] - 2026-12-22

### Added
- Knowledge corner (`knowledge/`): findings with quotes, sources and claims under the ASRP knowledge standard 1.2.
- Machine-readable files: `data/journal.jsonld`, `llms.txt`, `CITATION.cff`, `.asrp/project.yaml`.
- Licences: CC BY 4.0 for the articles and the hub's texts, MIT for code; `NOTICE` lists the exceptions (covers, third-party images).
- Russian twins of the article cards; banner and diagrams for light and dark themes and for phones.
- Checks for links, stale pages and private data.

### Changed
- `metadata.yaml` is the source of truth; README files and article cards are generated from it.
- The journal is described as self-published, with peer review not documented.

### Removed
- Covers of the articles, figure 2 and the PDFs of article 003; the published versions are on asrp.science.
- Build notes, records of the journal database, the list of unpublished drafts and the archived old README.
