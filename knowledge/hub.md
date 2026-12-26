# Hub map — asrp.science journal documents
# Карта хаба — документы журнала asrp.science

Inspira-X is not a medical device. No article here is a clinical validation, and nothing here is medical advice.

This map covers the whole body of the journal hub: three articles. For each, it says what the document claims, what it shows solidly, what it leaves open, and how it meets ASRP research. The claims are in `claims.yaml` (8 claims, 50 members). Every number below was counted from the files of this corner on 2026-12-22.

The claims were written by one run (`agent:2026-12-13:run-science-documents-hub`). As the task asked, the same run checked each claim against its members. That is a self-check, not an independent verification: 6 claims hold as worded, and 2 were reworded (on 2026-12-22 and 2026-12-26) and await a check. Five earlier claims are not here: four needed a member from a non-public study, and one did not hold. For every claim, `verification.notes` in `claims.yaml` says what was checked and, where needed, the narrower wording that holds.

To read a claim, open `claims.yaml` and take its `members`. Members of the form `science-documents:f-…` are findings of this corner: find each in `findings/<document>-bNN.yaml` and read its `quote` at its `locator`. Members such as `research-hub:c-…` and `hyperbolic-blood-plasma:t-main` live in the research corners. A link to something that is not public shows only that it exists: `target: closed` with a random key.

## 1. The corpus at a glance
## 1. Корпус в целом

| Document | Genre | Self-label and status as printed | Findings (core) | Research links |
|---|---|---|---|---|
| Inspira-X: pilot of a breathing biofeedback sensor (not a medical device) | research report | "Clinical Study, Issue No. 1, Sept. 13, 2025", DOI 10.66082/asrp-2026-001 | 45 (9) | 3 |
| Chrono-regulatory effects of the hyperbolic field (plasma, yeast, plants) | research report | "Experimental Report, Issue No. 3", June 2026, DOI 10.66082/asrp-2026-003 | 316 (12) | 32 |
| Reincarnation as an object of interdisciplinary research | hypothesis essay | "Theoretical Article, Issue No. 2, May 2026", DOI 10.66082/asrp-2026-002 | 369 (12) | 9 |

- **Findings:** 730 in total, of which 33 are core. Record status: 323 documented, 386 stated, 21 open. Basis: 392 study-text, 304 own-text, 34 own-data. No finding is above E1, and 12 of the 33 core findings are E0.
- **Sources:** 456, merged from 676 written. Resolution: 265 resolved, 141 probable, 50 unresolved. Attribution: 389 explicit, 57 named, 10 implicit. Kinds: 187 articles, 57 books, 22 ASRP studies, and 130 other items, mostly legal instruments and web pages in the reincarnation list.
- **Who writes:** all three articles share an ASRP author group. Three names stand on all three bylines. Every DOI uses 10.66082, ASRP's own prefix.
- **Weight:** the reincarnation article (34 PDF pages, about 216 references) and the chrono report (11 pages) carry most of the text. Inspira-X is 4 pages.

## 2. The documents one by one
## 2. Документы по одному

### 2.1 Inspira-X (`documents/inspira-x`)

**Claims.** A 4-week, single-group pilot (N = 77: 44 adults, 28 elderly, 5 children) of a two-belt biofeedback pneumograph reports better SpO2, respiratory rate, heart rate, spirometry and quality of life. The article concludes that Inspira-X beats the other breathing-correction systems it compared, most of all in the elderly.

**Solid.** The article calls itself a "pilot observational" study and says recruitment was outside clinical settings. It words its mechanism as a guess ("most likely", "one can hypothesize"). The percent-change column of Table 1 matches its pre and post means. The EN and RU texts carry the same numbers.

**Open.**
- "Statistically significant" is claimed with no named test, p-value or interval.
- Table 1 takes percent of the pre value, Table 3 of the pre/post midpoint, and the article does not say so. Table 2 QoL fits neither.
- Table 4 does not match Table 1.
- Table 4 compares five modes, but the Methods describe three.
- The References list 29 works, and only 5 are cited, all in the introduction.
- The header date (Sept. 2025) differs from the metadata date (2026-04-11).
- The text states nothing on review, ethics approval, consent or conflicts of interest.

Two findings failed verification: the n = 31 subset, and the publication-status summary.

### 2.2 Chrono-regulatory hyperbolic field (`documents/chrono-regulatory-hyperbolic-field`)

**Claims.** Three ASRP image-based experiments (blood plasma, yeast, microgreens) point to an emitter shifting the tempo of biological processes by channel: CH19 faster, CH21 slower, CH17 more yeast cells. The report presents this as "a reproducible but preliminary cross-system signal, not proof".

**Solid.** The report states these limits itself:
- The p = 0.027 plasma result is uncorrected and would not survive Bonferroni correction.
- The cycle, not the microscopy field, is the unit of replication.
- The plant microscopy may leak sample-level information.
- The radish biomass came out negative, and the report keeps that result.
- The CH19 yeast morphology prediction failed, and yeast cycle 1 inverts the order.
- The emitter is closed, which rules out independent reproduction.
- No ethics approval, donor consent or biosafety protocol is on record.
- The patent item is an application, not a granted patent.

It also places its effect sizes against the radical-pair bound and calls the gap unexplained.

**Open.**
- The abstract calls the unblinded 78 / 65 / 41 % clot frequencies blinded.
- The conclusion says "consistent across the three systems", while the discussion says "only partly".
- Section 2 and reference [3] say "protected by patent", while section 11 says application only.
- The blinded plasma pass used a fixed letter map (B always CH19).
- The preregistration claim stands beside the report's own caveats on those registrations.
- The plasma and yeast numbers are retellings of internal ASRP reports (`study-text`). The research corners hold those reports, and their reading is less favourable.

### 2.3 Reincarnation (`documents/reincarnation-interdisciplinary-research`)

**Claims.** Reincarnation can be studied as an interdisciplinary object rather than as faith. The article does this from five aspects:
- archetypal overflow and underflow;
- biophysical carriers, including tukdam;
- a hub-network model;
- a contact-anomalous strand;
- a speculative multidimensional ontology built on the Tree of Sephirot, with a "channel 13" time-stop.

A legal-futurology section adds what the article would mean for law. The article argues that a coherent five-sided description points to material worth further study.

**Solid.** The article says plainly that unambiguous empirical proof is absent. It labels the fifth aspect speculative, with an explicit disclaimer, and treats its physical sources there as analogies only. It keeps documented, academic and hypothetical layers apart. It records null results: Lott et al. found no EEG in tukdam, and no peer-reviewed replicated telepathy work exists. It derives a falsifiable prediction (P1, photon emission after tukdam, with a stated falsification rule) only from its empirical aspects. It says ASRP's own field data do not confirm its ontology. Most journal entries in its reference list print a DOI or PMID, and the list labels its own Wikipedia, YouTube and memoir entries as non-academic.

**Open.**
- The abstract speaks of "scientifically verified reincarnation" next to "no proof".
- Section 8 says it proposes no reforms, then makes "architectural proposals".
- The header says Issue No. 2, while the live site says Issue 1, Article 2.
- Reference [47] is described three ways.
- Reference [46] (a 2024 ASRP paper whose own results the article calls inconclusive) is cited for plant and plasma rate changes.
- Most legal and UAP statements are retellings that were not checked against their instruments.
- Only the abstract exists in EN; the body is RU only.

## 3. Claims across the hub
## 3. Утверждения по хабу

**What the hub shows solidly**

- `c-articles-state-own-evidence-limits`: all three articles state the limits of their evidence in their own words (preliminary signal; no unambiguous proof; pilot observational). Two conclusions then speak more strongly than these caveats.
- `c-documented-and-speculative-layers-kept-apart`: the two longer articles separate data, interpretation and speculation explicitly. The two inconsistencies in the reincarnation article are the exceptions.

**What the hub leaves open or overstates**

- `c-no-review-process-stated` (check pending): the hub holds no statement of a review process. The Crossref check covers identifiers only.
- `c-statistical-reporting-uneven`: the chrono report prints the caveats of its p-values, while Inspira-X claims significance without any test.
- `c-plasma-ch19-result-and-its-limits`: the plasma headline and the caveats the report prints beside it. The research hub reads the same data as not showing a field effect.
- `c-reincarnation-leans-on-asrp-field-programme` (check pending): the reincarnation article uses ASRP field work as an empirical correlate and bounds that use itself. The chrono report defines the effect as process tempo, not physical time.
- `c-publication-labels-disagree`: issue numbers and dates differ between headers and metadata.
- `c-reference-lists-wider-than-their-use`: the reference lists are long and used unevenly. The reincarnation list labels its own non-academic entries.

## 4. How the hub meets ASRP research
## 4. Связь с исследованиями ASRP

The chrono report is the published face of three research corners: `hyperbolic-blood-plasma`, `hyperbolic-saccharomyces` and `hyperbolic-agricultural`. Its research links mostly `explain` (retell) those corners. Where the research hub disagrees, the link is `disputed_by` or `qualifies`, for example `research-hub:c-blind-llm-pick-above-chance-not-evidence-without-randomised-cues`.

The Inspira-X article has links to the Inspira-X study; they are not public.

The reincarnation article reaches research through ASRP works it cites: the plasma framework preregistration, the 2024 forecasting paper and the dream works. Its own wording keeps those as preliminary.

The articles never present ASRP retellings as independent support. The corner records them as `explains` throughout (checker K22).

## 5. Not expressible in the format
## 5. Что формат не выражает

- The registry schema has no slot for a claim's record status. It is written in `notes_en` and `verification.semantic`.
- Claims were self-checked by their writer, as the task asked. An independent pass is still owed.
- A finding may point to a PDF page only through the text extract in `files/`. The `documents/<slug>/../../knowledge/files/…` locator form is a workaround for checker rule K3 and should be settled in the standard.
