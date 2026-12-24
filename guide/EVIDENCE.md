**English | [Русский](EVIDENCE.ru.md)**

[← Journal documents](../README.md) · [Guide index](README.md)

<div align="center">

# Claimed versus shown

</div>

## Claimed versus shown

The journal is **self-published** and the repository **mirrors** it: it does not verify the articles' scientific claims (see the [disclaimer](ETHICS.md#disclaimer)). The table separates what is *recorded in the repository*, what is a *self-report* (a statement by the authors or repository owners that cannot be checked from the repository alone), what is *claimed only*, and what is *not in the repository*. Each row gives its source path and a verbatim quote.

Inspira-X is not a medical device, and nothing here is medical advice.

<!-- visual:evidence -->
<picture>
<source media="(max-width: 600px) and (prefers-color-scheme: light)" srcset="../guide/assets/evidence-mobile-light.en.svg">
<source media="(max-width: 600px)" srcset="../guide/assets/evidence-mobile-dark.en.svg">
<source media="(prefers-color-scheme: light)" srcset="../guide/assets/evidence-light.en.svg">
<img src="../guide/assets/evidence-dark.en.svg" width="100%" alt="Claimed and shown. 001: before and after averages in one group, no comparison group or test. 002: an essay without an experiment. 003: a preliminary signal, not proof; not significant after correction">
</picture>
<!-- /visual -->

| Topic | State | Source (path and verbatim quote) |
|---|---|---|
| Peer review of the journal | no review record | `metadata.yaml` “peer_review: not documented” |
| DOIs | compared with Crossref on 2026-12-22: titles match, record type `dataset`, no ISSN | `metadata.yaml` “crossref_type: dataset” |
| 001: statistically significant effect, better than other methods | claimed only; no statistical test and no comparison group described | `documents/inspira-x/content.en.md` “The presence of a statistically significant positive impact on objectively evaluated breathing parameters was demonstrated.” |
| 001: elderly effect "unattainable" with other methods | claimed only; no comparison arm described | `documents/inspira-x/content.en.md` “which is practically unattainable with other correction methods” |
| 001: pre/post means (for example SpO₂ 94.2 to 98.0, N=<!--n:a001_n-->77<!--/n-->) | self-reported, one group, no comparison group, so the change cannot be attributed to the device; no raw data in the repository | `documents/inspira-x/content.en.md` “94.2 ± 1.9” |
| 002: reincarnation as a scientific paradigm | claimed only; the article concedes it | `documents/reincarnation-interdisciplinary-research/content.en.md` “even in the absence of unambiguous empirical proof” |
| 002: fifth aspect | self-declared speculative | `documents/reincarnation-interdisciplinary-research/content.en.md` “openly and explicitly qualified by the authors as speculative” |
| 002: "scientifically verified reincarnation" | a phrase of the abstract; nothing in the article verifies it | `documents/reincarnation-interdisciplinary-research/content.en.md` “scientifically verified reincarnation” |
| 003: a field effect on plasma and yeast | self-reported as "a confirmed, though preliminary, empirical line" | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “These two aspects we regard as a confirmed, though preliminary, empirical line of work.” |
| 003: overall verdict | self-reported as not proof | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “This is a reproducible but preliminary cross-system signal, not proof” |
| 003: its negative results | recorded in the article | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “The direct morphological test, however, did *not* confirm the prediction.” |
| 003: the one significant blinded detector (p = 0.027) | does not survive multiplicity correction, by the article's own account | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “after correction for multiplicity (Bonferroni over” |
| 003: external replication | precluded, by the article's own account | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “independent reproduction by an external group from the published data is precluded” |
| 003: blind percipient survey (one person guessing the exposure) | at chance level, by the article's own account | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “does not distinguish treated from control above chance” |
| 003: blind LLM panel on the plant images | at chance level (51%); the abstract does not mention it | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “the classes (51%, chance level)” |
| 003: size of the effects | far above the upper bound estimated for the best-supported known weak-field mechanism (radical pairs, about 10 ppm); the article calls the gap unexplained | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “this scale gap remains unexplained” |
| 003: ethics of the plasma line | no record of approval or donor consent | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “contains no records of ethics-committee (IRB) approval” |
| 003: patent | an application under examination; none granted | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “no patent has been granted on it” |
| 003: yeast preregistration osf.io/vxkum | not publicly accessible | `documents/chrono-regulatory-hyperbolic-field/content.en.md` “Not publicly accessible at the time of report preparation (HTTP 401)” |

**Not yet done, as the repository shows it:** no review, editorial or acceptance record; no raw data for any article; no statistical method or ethics statement in 001; no experiment in 002 (section 9 of its Russian PDF lists predictions P1 to P4 as proposals); no randomized plant comparison in 003 (all 13 cells of the planned trial are empty, per its section 5); no English full text of 002; no ISSN recorded.

## Article 001: numbers and tables

`tools/facts.py` recomputes the percentage column of the three change tables of article 001 from each row's own pre and post values (tolerance 0.5 percentage points; the mMRC row, whose post value is a range, is skipped). The table below uses the value before as the base, as Table 1 of the article does. <!-- claim:s-jrn-001-five-of-twelve -->Of **<!--n:tables_checked-->12<!--/n-->** rows checked, **<!--n:tables_bad-->5<!--/n-->** do not recompute:<!-- /claim:s-jrn-001-five-of-twelve -->

| Table | Row | Stated % change | Recomputed from the row's own values |
|---|---|---:|---:|
| Table 2 (n=31) | QoL (0–100), 58.7 to 74.9 | <!--n:t2_qol_stated-->19.11<!--/n-->% | <!--n:t2_qol_calc-->27.6<!--/n-->% |
| Table 3 (elderly, n=28) | RR, 17.4 to 12.6 | <!--n:t3_rr_stated-->32.00<!--/n-->% | <!--n:t3_rr_calc-->27.6<!--/n-->% |
| Table 3 (elderly, n=28) | QoL, 55.1 to 73.4 | <!--n:t3_qol_stated-->28.48<!--/n-->% | <!--n:t3_qol_calc-->33.2<!--/n-->% |
| Table 3 (elderly, n=28) | HR, 82.3 to 73.8 | <!--n:t3_hr_stated-->10.89<!--/n-->% | <!--n:t3_hr_calc-->10.3<!--/n-->% |
| Table 3 (elderly, n=28) | FEV1, 74.2 to 82.1 | <!--n:t3_fev_stated-->10.11<!--/n-->% | <!--n:t3_fev_calc-->10.6<!--/n-->% |

All <!--n:t1_checked-->6<!--/n--> rows of Table 1 recompute. The Table 3 values follow another rule: they equal the change divided by the midpoint of before and after. Table 2 QoL fits neither rule. The article names no rule. They are listed on [Open questions](OPEN.md).

## Article 003: the headline and the weakest evidence

The abstract of 003 opens with the plasma clotting frequencies 78%, 65% and 41% and calls the analysis blinded. <!-- claim:f-chrono-abstract-unblinded-as-blinded -->In the article's own method section these come from an *unblinded* pass, and the article names the risk: “label priming: a model that sees the channel designation tends to "confirm" the expected hypothesis” (`documents/chrono-regulatory-hyperbolic-field/content.en.md`, section 3.1).<!-- /claim:f-chrono-abstract-unblinded-as-blinded --> The blinded analysis is described as the decisive protocol, but each channel always had the same letter in it. The best blinded detector, 57.9% against a chance level of 33.3%, is the one with p = 0.027 that loses significance after correction. The yeast result rests on two of three cycles, and cycle 1 inverts the order. The plant part is called preliminary and non-confirmatory by the article itself.

## What the authors themselves flag

Both 002 and 003 mark the limits of their own claims, and the repository carries those markers verbatim in the Markdown files: 002 labels its fifth aspect speculative and notes that the hyperbolic-field material is used as a theoretical frame; 003 has a Limitations section (8), an Ethics section (10) and a Conflict of interest section (11). This hub repeats them as the authors' statements. Its own caveats are the ones on the article cards, on this page and in [Open questions](OPEN.md).
