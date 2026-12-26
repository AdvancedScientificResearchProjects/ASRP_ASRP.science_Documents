**English | [Русский](OPEN.ru.md)**

[← Journal documents](../README.md) · [Guide index](README.md)

<div align="center">

# Open questions

</div>

## Tables and gaps of article 001

Arithmetic observations on the tables of `documents/inspira-x/content.en.md`; the repository does not say which value is intended, and the source files were not changed.

1. **Two ways of counting percent.** Table 1 divides the change by the value before; Table 3 divides it by the midpoint of before and after. The article does not say so, and the two tables cannot be compared directly. <!--n:tables_bad-->5<!--/n--> of the <!--n:tables_checked-->12<!--/n--> percentages checked do not recompute from the value before. Four of them, all in Table 3, follow the midpoint rule; the fifth, Table 2 QoL (58.7 to 74.9, stated <!--n:t2_qol_stated-->19.11<!--/n-->%), fits neither way (27.6% or 24.3%). Details: [Claimed versus shown](EVIDENCE.md#article-001-numbers-and-tables).
2. **Text against table.** The text says RR fell "by more than <!--n:t1_rr_text-->25<!--/n-->%", while Table 1 gives -<!--n:t1_rr_stated-->24.70<!--/n-->%.
3. **Table 4 against Tables 1 and 2.** The Inspira-X row of Table 4 (SpO₂ +3.0, RR –5.1, HR –8.9, QoL +19.4) differs from the absolute changes in Table 1 (SpO₂ +3.8, RR -4.1, HR -6.8) and Table 2 (QoL +16.2).
4. **Comparator rows without arms.** Table 4 lists <!--n:cmp_rows-->5<!--/n--> modes (Inspira-X, slow in-out breath, Buteyko / VEDB, pattern 4-4-4-4, pattern 4-7-8); the methods section describes no comparison arm for the four others.
5. **No statistical method, ethics, consent or conflict-of-interest statement** is given, although the conclusion speaks of "statistically reliable methods", and the sample includes children and elderly participants recruited outside clinics. <!-- claim:s-jrn-inspira-patent-application -->A patent application on the device, KZ 2025/0914.1, was filed on 2025-09-20; its last documented status is of 2025-12-17 ([record](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub/blob/main/docs/applications/kz-2025-0914-1.md)).<!-- /claim:s-jrn-inspira-patent-application --> It is an application, not a granted patent. This hub does not record whether any author is an applicant.
6. **Dates.** The header says Sept. 13, 2025, the DOI year is 2026, the database date is 2026-04-11.
7. **mMRC row.** Table 2 gives a median of 2 before and "0–1" after, a change of -1.3 and 14.6%. These do not agree with each other: -1.3 from 2 is 65%. This row is not among the percentages counted above.
8. **"Maximum effect" in the elderly.** Their SpO₂ gain in Table 3 is +3.2, less than the +3.8 of the whole sample in Table 1.
9. **Who is counted.** Table 2 covers n=31 of the 77 participants; the article does not explain the choice.
10. **What was measured with what.** The measuring instruments are not named, and no output of the Inspira-X device itself is reported.
11. **Comparators from the same training.** Three modes that Table 4 compares with Inspira-X (slow breathing, 4-4-4-4 and 4-7-8) are also modes of the article's own training programme (section 2.3).

## Other inconsistencies

1. **Article 003, patent wording.** Section 2 says the exposure system is "protected by patent of the Republic of Kazakhstan KZ 2025/1095.1"; section 11 says it is an application and that no patent has been granted. Section 11 also says “the rights holder being ASRP LLP” (`documents/chrono-regulatory-hyperbolic-field/content.en.md`, section 11). This is the article's own statement; this hub takes no position on who holds the rights. The public record of the application is in [ASRP_Patents_Hub](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub/blob/main/docs/applications/kz-2025-1095-1.md). An application is not a granted patent.
2. **Article 003, "confirmed".** Section 6 calls the plasma and yeast aspects "a confirmed, though preliminary, empirical line of work", while section 3 says the plasma p-value does not retain significance after correction.
3. **Article 003, preregistration.** The introduction says each study is "preregistered on OSF prior to data collection", and reference [1] repeats "prior to data collection". But reference [1] is a framework preregistration, reference [2] (yeast) is not publicly accessible, and no registration is cited for the plants. <!-- claim:s-jrn-registered-day-after -->According to ASRP's plasma study record, the framework was registered one day after the first donor session, so for that session the registration was not prospective.<!-- /claim:s-jrn-registered-day-after -->
4. **Article 003, Figure 1.** The right panel shows a "Groq (LLM blinded)" detector at 33.3% that the running text never mentions, and shows GPT-5 only by its batch result (46.7%), not by its blinded comparative result (23.6%, 13/55). The title speaks of 19 sets, but some bars rest on 15 or 18 (the first point is flagged in `documents/chrono-regulatory-hyperbolic-field/images/figures/metadata.yaml`).
5. **Article 003, dates.** <!-- claim:s-jrn-crossref-deposit-dates -->Cover date June 2026; publish date in the Crossref deposit 2026-07-18; deposit submitted and database date 2026-07-19.<!-- /claim:s-jrn-crossref-deposit-dates --> The repository notes the difference and does not reconcile it.
6. **Article 002, issue number.** PDF header "Issue №2" against live site "Issue 1 · Article 2"; unresolved.
7. **Article 002 against 003.** 002 (May 2026) refers to empirical correlates of time modulation in plant germination and plasma reaction rates (Russian PDF); 003 (June 2026) says its plant photographs carry no evidential weight and the plasma p-value fails correction. How they relate is not discussed in either.
8. **Article 003, abstract.** The abstract gives 78%, 65% and 41% as the yield of "a blinded multi-method analysis"; section 3.1 says they come from a direct *unblinded* count. On photographs with a label the values are 71%, 62% and 54%.
9. **Article 003, blinding.** The blinded protocol used one fixed letter for each channel (0→A, 19→B, 21→C), so a preference for a letter cannot be told from a preference for a channel. The 19 sets come from 5 of the 7 donors, and the binomial test treats them as independent.
10. **Article 003, conclusion against discussion.** Section 9 calls the response "consistent across the three systems"; the discussion says the directionality is "only partly consistent". CH19 is neutral for yeast cell number, and the plants have no comparison by channel.
11. **Article 003, small numbers.** <!-- claim:s-jrn-exact-binomial-0024 -->An exact one-sided binomial test for 11 of 19 at 1/3 gives p = 0.024, not 0.027.<!-- /claim:s-jrn-exact-binomial-0024 --> The dataset of 101 photographs is described as 40 plus 34, which is 74; the article does not account for the other 27.
12. **Article 002, abstract.** It speaks of the implications of "scientifically verified reincarnation" and, in the same abstract, of "the absence of unambiguous empirical proof". This hub holds no evidence that reincarnation has been verified.
13. **Article 002, field data.** Section 5 says the authors of reference [46] rate their results as inconclusive (R² ≈ 0.111) and uses the field only as a theoretical frame. Section 7 says ASRP experiments show "empirical correlates" of the effect, and cites the same [46].

## Missing records

- **Peer review.** No reviewer, editor, review report, submission date or acceptance date anywhere in the repository.
- **ISSN.** None in the Crossref records or in this repository (checked 2026-12-22). Crossref types the records as `dataset`, not as journal articles.
- **Ethics.** No ethics, consent or biosafety record for 001's participants or 003's plasma donors (003 states this about the plasma line itself).
- **Raw data.** None in the repository, for any article.
- **English full text of 002.** Only the abstract is in Markdown; the full text is the <!--n:pdf_002_pages-->34<!--/n-->-page Russian PDF.
- **Journal name.** The article pages say "ASRP Journal of Ontology & Complex Systems", Crossref says "ASRP Science", article 003 says "ASRP.science".
