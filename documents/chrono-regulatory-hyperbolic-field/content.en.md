# Chrono-regulatory effects of the hyperbolic field in blood plasma, yeast and plants

*(Combined report on three experimental studies)*

*From field exposure to measurable biological effects: a comparative analysis of three model systems*

**Authors:** Denis Banchenko (0000-0002-1286-2981), Valeria Ovseannicova (0009-0005-5038-465X), Mykhailo Kapustin (0009-0004-6680-7349), Kyryl Zmiienko (0009-0006-6346-8286)

Experimental Report | Issue No. 3 | June 2026 | DOI: [10.66082/asrp-2026-003](https://doi.org/10.66082/asrp-2026-003)
> **Hub note, not part of the article.** Self-published; peer review is not documented. The report calls its result preliminary, "not proof". The 78%, 65% and 41% clot frequencies in the abstract come from an unblinded pass (section 3.1), and p = 0.027 does not survive correction. The report states that the project documentation available to it contains no record of ethics approval or donor consent (section 10). This is not evidence of any effect in patients, and not medical advice. [Article card](README.md)
## Abstract

This report brings together three independent ASRP experiments that test a single hypothesis: that exposure to the hyperbolic field shifts the tempo of biological processes. In human blood plasma, a blinded multi-method analysis yielded a coagulation-advancement order CH19 > control > CH21 (clotting frequency 78%, 65% and 41% respectively; under blind comparison Gemini 2.5 Flash selected CH19 as the most coagulated in 57.9% of cases, p = 0.027; 7 donors). In *Saccharomyces cerevisiae* yeast cultures, three independent methods consistently showed the highest density under CH17 (+83% relative to control) and the lowest density under CH21 (−21%) in two of three cycles. In plants, in addition to a preliminary self-reported biomass measurement (kale +34%), quantitative microscopy of the broccoli-microgreen epidermis showed that the "control" and "treated" sets are reliably distinguishable by cell-structure pattern at the frame level (a classifier on DINOv2 embeddings — balanced accuracy 92%, permutation p = 0.001; in the same direction, nucleus prominence +55% and structural orderliness), however owing to pseudoreplication and uncontrolled imaging this is a preliminary, non-confirmatory signal. We separate the measurements, their interpretation, and hypotheses about the mechanism; the latter we consider speculative and as yet untested. This is a reproducible but preliminary cross-system signal, not proof; on its basis we outline further controlled experiments.

**Keywords:** hyperbolic field, chrono-regulation, blood plasma, yeast, *Saccharomyces cerevisiae*, plant physiology, bioelectromagnetics, field exposure, circadian rhythms, cross-system comparison, combined study.

## 1. Introduction

Three ASRP studies test one shared hypothesis: that exposure to the hyperbolic field can *chrono-regulatorily*[^1] shift the dynamics of biological systems. All three works rely on a common per-channel protocol in which the channel designations are *software identifiers* of the emitter's control software, not physical descriptions of the field. **CH0 / Control:** samples outside the exposure zone, setting the baseline. **CH17:** the channel that proved to be the strongest growth enhancer in the yeast study, its effect a priori unknown and discovered a posteriori. **CH19:** a channel labelled by the developer as "acceleration", from which an accelerated life cycle or accelerated process kinetics is expected. **CH21:** a channel labelled by the developer as "deceleration", from which a delayed but dense final stage is expected.

The precedent for the CH19 / CH21 per-channel directionality is set by the blood-plasma study, where the "acceleration" channel should correspond to more advanced coagulation and the "deceleration" channel to a delayed one; this directionality is carried over as a working hypothesis into the yeast study. The cross-system design is to test whether the same per-channel directionality reproduces across fundamentally different biological contexts — plasma clotting, fermentative yeast growth, and plant development — using different, methodologically independent image-analysis tools, both multimodal language models and specialized computer-vision and machine-learning models. Each study is preregistered on OSF prior to data collection [1, 2]. The exposition below unfolds in three aspects: first plasma clotting (the most mature evidential line), second yeast growth, third the plant observations, whose epistemic status is deliberately held at the level of a preliminary illustration and explicitly separated from the first two.

[^1]: By chrono-regulation we mean here a local modulation of the tempo of processes occurring in the sample, not an effect on physical time as such; the term is used as the working operational designation of the observed shift in kinetics.

## 2. Abstract hyperbolic-field emitter

The exposure source in all three studies is the Fractal Biomedical Hyperbolic Field System (FBHFS), protected by patent of the Republic of Kazakhstan KZ 2025/1095.1 [3]. Here the system is described abstractly — only insofar as needed for design reproducibility. The field is formed by a six-node emitter array in a fixed working zone; the channels CH0/CH17/CH19/CH21 are software identifiers of the control software that set the field-control mode, not a physical parameter in explicit form; samples are placed at fixed positions relative to the array, and the control is moved outside the exposure zone — for plasma, to a distance of 1.5 m from the emitters.

The hardware implementation, the physical field parameters, and the channel semantics are proprietary and are not included in the paper: the subject of consideration is the observable responses and their independent verification, not the design of the source.

## 3. Aspect one. Blood plasma: coagulation as a readable tempo scale

Plasma clotting is chosen as the first aspect because coagulation forms a natural, monotone and visually readable scale of process advancement — from clear plasma through early fibrin and a partial clot to full coagulation and, at the extreme end, lysis [40, 41]. It is precisely this system that sets the working precedent of per-channel directionality, which is then tested on yeast and plants.

### 3.1 Reasoning one

If the hyperbolic field indeed modulates the tempo of processes, then on the monotone coagulation scale the "acceleration" channel should shift a sample toward more advanced stages, and the "deceleration" channel should hold it at earlier ones. Then the expected order of clotting advancement is CH19 > Control > CH21: acceleration brings some samples to the extreme stage up to lysis, deceleration leaves an intermediate picture predominating. The result should be read specifically as a *rank* statement about the order of channels, not as a point estimate of the absolute clot frequency, since the latter is sensitive to lighting, tube geometry, and imaging resolution. The key methodological risk here is label priming: a model that sees the channel designation tends to "confirm" the expected hypothesis, so the decisive protocol is a blinded one, in which the channels are renamed to neutral samples A/B/C.

### Methods

Blood from seven donors was centrifuged at 2000 rpm for 5 min; plasma from four tubes was pooled and distributed into four samples — two controls at a distance of 1.5 m from the emitters, one in CH19 and one in CH21. Exposure lasted about 1 h 12 min at a sample volume of 1–1.5 mL and a constant temperature of 17°C maintained by a smart-home system. Time-lapse imaging was performed with a smartphone at 4032×3024 (12 MP) with bottom LED backlighting of the glass tubes, HEIC→JPG conversion, a rate of one frame per 5 min, and a duration of 24–48 h per sample. The final dataset (internal identifier ECP-2026-04-04) comprises 101 photographs: 40 labelled single-channel images (13 control, 14 ch19, 13 ch21) and 34 multi-channel ones (75 tubes). The effect was subsequently reproduced by a single operator (V. Ovseannicova); no independent multi-laboratory reproduction exists yet. Stages were coded on a scale of none / early fibrin / partial clot / full coagulation / lysis.

The analysis was performed in four methodologically independent passes [4, 5, 6]. The first — a direct multimodal image analysis by Claude Opus 4.6 in unblinded mode. The second — an automated computer-vision and machine-learning pipeline: SAM-2 segmentation [9] with OpenCV, GLCM texture metrics [53], and zero-shot stage determination on SigLIP2 [11]. The third, forming the main evidential base, — a multi-provider image analysis by language models (GPT-5, Gemini 2.5 Flash, Perplexity Sonar Pro, Mistral Pixtral Large) under a *blinded* protocol with the mapping 0→A, 19→B, 21→C, repeated three times per provider (164 verdicts) at full resolution 3024×4032. The fourth — specialized computer-vision and machine-learning models on an RTX 3060: zero-shot CLIP (BiomedCLIP [52], SigLIP2-base/SO400M), a linear classifier on top of DINOv2-large [10] (with frozen features, leave-one-set-out and leave-one-patient-out cross-validation), and a multi-stage pipeline (SAM-2 → embeddings). The statistics relied on a one-sided binomial test with the null hypothesis rate = 33.3%, and the robustness of the linear classifier was assessed over ten random initializations.

### Results

The expected coagulation-advancement order CH19 > Control > CH21 reproduces across several independent architectures. By direct unblinded count with Claude Opus 4.6 (pooled, 55 photos), clot frequency was 78% for CH19, 65% for control and 41% for CH21; on the labelled subset (40 photos) — 71% (10/14) versus 62% (8/13) control and 54% (7/13) CH21 (Fig. 1). CH19 is the only channel in which lysis was observed (image IMG_3284, 19.2.1, patient-02), consistent with the advanced end of the coagulation life cycle (direct comparison of tubes from a single donor — Fig. 2); by automated computer-vision analysis it nonetheless yielded fewer discrete clots (5.64 versus 8.92, −37%) and a smaller clot area (0.52% versus 0.90%, −42%) with a higher GLCM contrast (+28%, 5.26 versus 4.12) and a SigLIP2 lysis score +20% relative to control — a picture of a coalesced rather than granular mass. CH21 showed the lowest tube frequency (41% pooled versus 54% on the labelled set) with an edge density of +113% (0.0034 versus 0.0016) and an almost complete absence of the intermediate stage (1/17 partial clot), i.e. dense full coagulation in the poured samples. The control occupied the expected intermediate position: 65% pooled (13/20) and 62% labelled (8/13), on average 8.92 clots, area 0.90%, GLCM contrast 4.12, with no cases of lysis.

The decisive element is the blinded part (Fig. 1). The most significant blinded detector — Gemini 2.5 Flash in comparative mode at full resolution — identified CH19 as the most coagulated in 57.9% of cases (11/19) versus 15.8% for CH21 and 26.3% for control, which is 24.6 percentage points above the chance level of 33.3% and gives p = 0.027 (at 512px the same detector gave 47.4%). The linear classifier on top of DINOv2-large (leave-one-set-out cross-validation) — the only computer-vision model above chance and at the same time deterministic — gave 47.4% (9/19) with 21.1% CH21 and 31.6% control, i.e. +14.1 points above chance (p = 0.15; 47.8% under a 5-fold split); by patient, CH19 won in P02 (60%) and P04 (100%) but dropped to zero in P05 (0%). GPT-5 in batch mode (full resolution, three runs) selected CH19 in 46.7% (7/15), but in comparative mode inverted to CH21 (50–61%), and in the blinded comparative mode fell to 23.6% (13/55) — statistical significance was not reached (a preliminary observation; the individual runs do not add up to a stable signal). Perplexity Sonar Pro consistently selected CH19 (53.3%, 8/15) and never selected the control (0/15), which serves as the strongest demonstration of priming: on identical photos the blinded batch run gave 53% CH19 versus 0% in the unblinded mode (significance not reached). Mistral Pixtral Large (512px) stayed above chance in both modes (comparative 44.4%, 8/18; multi-tube 54.5%, 12/22) with an any-coagulation ordering CH19 56.8% > CH21 29.7% > Control 9.5% (significance not reached on the small sample). Zero-shot CLIP models did not distinguish the channels and stayed at or below chance: BiomedCLIP 36.8% (7/19, p = 0.46), SigLIP2-base 31.6% (6/19, p = 0.65), SigLIP2-SO400M 26.3% (5/19, p = 0.81). Finally, the multi-stage pipeline showed that segmenting the plasma *degrades* the result — the signal is partly carried by the tube context: DINOv2 dropped from 47.8% on the full photo to 34.3% on the SAM-2 crop and 32.8% on the HSV crop, at full coverage 98/98.

### Interim summary

The order CH19 > Control > CH21 is robust to blinding and was reproduced by several independent architectures: in the absence of an effect all models would give about 33% (chance), whereas the blinding-robust models give 46–58%. The only statistically significant detector on the 19 sets is Gemini (p = 0.027), the remaining figures we treat as a converging but preliminary observation. Blinding here is not a formality but a necessary condition [35, 36]: unblinded prompts invert the verdicts owing to label priming — this is statistically significant for only one detector out of six (Gemini). Importantly, p = 0.027 is the only uncorrected value among the many tested detectors, modes (comparative/batch), and resolutions (512px/full); with this number of comparisons the family-wise error probability is high, and after correction for multiplicity (Bonferroni over ≈6 primary detectors would give a threshold of ≈ 0.008; or a permutation correction) this result does *not* retain significance. We therefore treat it as exploratory (hypothesis-generating) rather than confirmatory: the signal requires a preregistered primary detector, an expanded sample, and independent confirmation.

## 4. Aspect two. Yeast (*S. cerevisiae*): growth as a readable tempo scale

The second aspect is the fermentative growth of *Saccharomyces cerevisiae* — a system in which the tempo of the process is read not from a clotting stage but from the density of the cell population. The full title of the study is "Chrono-Regulatory effects of hyperbolic-field modulation on the fermentation dynamics of *Saccharomyces cerevisiae*"; it carries over to yeast the working directionality hypothesis established on plasma.

### 4.1 Reasoning two

Carrying the plasma precedent over to yeast requires caution, since the channel hypotheses here are heterogeneous. From the "deceleration" channel (CH21) a reduced population density is expected — a direct analogue of a delayed stage, and this prediction is testable by direct cell counting. The hypothesis of the "acceleration" channel (CH19), however, is not so much *quantitative* as *kinetic-morphological*: accelerated division at a fixed imaging moment may not increase the final cell number (the population manages to reach the same phase) but should manifest in morphology — thinner and more elongated cells, a different budding profile. Therefore, for CH19 a match of the cell number with the control should be read as an *expected*, not a null, result, while the decisive test becomes the direct morphological one. The CH17 channel was not part of the original directionality at all and was treated as an a posteriori finding. The results should be read as rank agreement between methodologically independent counting methods, and per-field p-values only descriptively, since the unit of replication is the experimental cycle, not the individual microscopy field.[^2]

[^2]: Using individual fields as independent observations would be pseudoreplication [34]; hence the per-field p-values are reported as descriptive indicators of spread, not as inferential tests of the channel effect.

### Methods

Cell density was triangulated across the microscopy fields of three experimental cycles (001/002/003) methodologically independent routes [7] (a laboratory study at arcanum12th.education, the April 2026 cohort). Cellpose cyto2 [8] (version 3.x, diameter about 18 px when downscaled to 1100 px) performed instance segmentation and computer-vision cell counting, valid only at 100× magnification (398 fields) and systematically undercounting by about 40% in dense fields. Segmentation-free occupancy (textural energy with Otsu thresholding and Canny edge density) estimated the area fraction occupied by cells and was applied to all 972 fields of the three cycles. Blind image scoring by a language model (Claude Opus 4.8 with neutral file names and undisclosed channel) covered 920 fields. Finally, per-cell morphometry from the cyto2 masks at 100× (area, eccentricity, major-to-minor axis ratio, contour solidity) served as a direct test of the CH19 morphological hypothesis. Method agreement at 100× was Spearman ρ = 0.81–0.89 (cyto2↔occupancy 0.88), and at 10× occupancy↔language model 0.62.

### Results

In cycles 2–3 the CH17 channel proved the highest in density and the strongest growth enhancer, although its effect was a priori unknown. By count at 100× it gave a mean 205 / median 196 versus 112/107 for control, i.e. +83% (about ×1.6–1.8); occupancy was 0.608 at 10× and 0.433 at 100× (above the control 0.580/0.321), the blind language-model score — mean 500 versus 310 (+61%), and the mean cell area was 12.7% smaller than the control. CH17 held rank #1 across all methods and both cycles (per-field Kruskal–Wallis <1e-4, descriptive). The density contrast is visible in a direct comparison of fields (Fig. 4). CH21, by contrast, gave the lowest density — mean 88 / median 78 at 100× (−21%), occupancy 0.460/0.259 (below control), blind language-model score median 200 versus 310 (−35%), rank #4 across all methods and both cycles — which is consistent with the deceleration prediction.

The CH19 channel matched the control in cell number — mean 118 / median 116 (+5%), blind language-model score median 290 (−6%), occupancy 0.572/0.342 (near control) — i.e. it gave exactly the *expected* cell-number-neutral result, since its hypothesis is kinetic-morphological, not quantitative. The direct morphological test, however, did *not* confirm the prediction. CH19 cells turned out to be 7.6% smaller in area (p ≈6e-5, descriptive; n = 110 versus 82), but this shift is *not* specific to CH19 — all channels were smaller than the control (CH17 −12.7%, CH21 −6.1%). By the discriminating shape metric, CH19 cells were not more elongated but rather rounder (eccentricity 0.544 versus 0.560, Δ ≈ 0.016, p = 0.039 descriptive); the axis ratio did not differ (1.246 versus 1.256, non-significant); the budding profile flat. Thus for CH19 only the predicted cell-number neutrality is confirmed, but *not* the prediction of thinner and elongated cells and not accelerated division: the division-rate hypothesis is simply untestable on static images and requires time-lapse imaging, OD600 doubling time [42], and viability staining (Fig. 3).

An important caveat is cycle 1 (only occupancy available), which actively inverts the order: CH21 is the densest in it (0.246, +74% versus control 0.141), and CH17 is only rank 2. The inversion is robust within cycle 1 across all three computer-vision metrics (per-field P(CH21>CH0)≈81–83%), i.e. it is a genuine sign inversion, not an outlier; however cycle 1 was imaged under a different protocol (absolute occupancy about 0.14 versus about 0.45 in cycles 2–3), which itself limits comparability. In total, two of three cycles support the order CH17↑/CH21↓, and one contradicts it; the count rests on N = 2 cycles with 100×-data. This is a directional reproducible signal in cycles 2–3, but preliminary: for confirmation, at least five cycles under a unified imaging protocol are required.

## 5. Aspect three. Plants: preliminary observations

The third aspect remains predominantly observational. The photographic material carries no evidential weight: it does not form a controlled series and does not allow the exposure effect to be read off. Separately from it, a preliminary self-reported biomass measurement was obtained for two crops (radish, kale), which is presented below with a full statement of its limitations. Additionally, a quantitative analysis of the leaf-epidermis microscopy of microgreens (52 frames) was performed: the control and treated sets are reliably distinguishable at the frame level by cell-structure pattern, but owing to pseudoreplication and uncontrolled imaging this result too is preliminary and non-confirmatory. The plant part therefore rests not on the photographic material but on the preliminary biomass measurement below.

### 5.1 Reasoning three

If the per-channel directionality were universal, it should also manifest in plant development — accelerated germination and growth under CH19, delayed development under CH21; by evidentiary standards such an exposure should be assessed within the framework of biostimulants, where an effect is recognized only under a controlled design and quantitative endpoints [43]. However, expecting a readable signal here is premature: the plant part was collected without randomization, without quantitative endpoints, and without paired controls under comparable conditions. The section should therefore be read not as a hypothesis test but as an inventory of the available observations. Any visible contrast between trays here is by default explained by uncontrolled confounders, not by field exposure.

### Available data

The agricultural part is represented exclusively by photographs — 23 images in total over the period from 2026-05-02 to 2026-06-10; the imaging subjects are plants, peas, chickpeas, and microgreens. This is the entire body of observations: no quantitative measurements (germination, height, biomass), growth-condition protocols, or randomization records were kept. The images capture the state of the trays at individual moments in time and do not form a controlled series.

### Why the photographic material is not offered as evidence

The only dated photographic comparison "exposed versus control" (peas and microgreens, 2026-06-04) we deliberately do *not* present as evidence: it is a single replicate, the exposure channel is *not* specified in the source data, and the visible difference between the trays is explained by abundant white mould on the control — an uncontrolled confounder that suppresses development independently of exposure. The attribution of the microgreens to the CH17 channel (image 2026-06-10) rests only on the free text of the manifest: there is no label in the frame, no paired control, and the assignment remains unverified. The plant part therefore rests not on the photographic material but on the preliminary biomass measurement below.

### Preliminary biomass measurement (radish, kale)

Separately from the photographic material, for two crops — radish and kale — a preliminary measurement of harvest biomass was obtained in an "exposed (CH17) versus control" scheme, with three replicates per crop (Fig. 5). Kale shows a consistent excess of biomass in the exposed samples across all three replicates, on average about +34%. For radish the measured effect is negative (on average about −21%), and it is precisely the negative sign that we retain as the result. The opposite sign for two closely related crops under the same exposure we do *not* interpret as a field effect: a mix-up of groups during collection is more likely, but this is an unproven conjecture. Only in this hypothetical scenario would radish give about +28%.

These numbers are self-reported masses provided by the performers: there is no photo/video documentation of the weighing, no container labelling, and no growth methodology, the scale is a pilot one (n = 3), and the units of measurement are not specified in the source. The biomass data are therefore presented as a *preliminary signal*, not a proven effect; their most robust part is the excess in kale that is consistent across the three replicates.

### Epidermis microscopy: the cell-structure pattern

Besides biomass, a separate microscopy set of the leaf epidermis of broccoli microgreens (*Brassica oleracea*) was collected: 52 frames taken with a phone through the eyepiece (bright-field imaging, without scale calibration), in two subfolders — "Control" (control, 34 frames) and "Fractal" (treated, channels CH17+CH19 with a transferred fractal, deployment on the emitter, 18 frames). An early set of 8 frames showed no differences in cell size or colour; the researcher indicated that what matters is not the size but the *pattern* of the cellular mosaic. On the larger set, therefore, methods robust to the absence of calibration were applied: embeddings of a pretrained model (a test of "are the classes distinguishable at all"), dimensionless nucleus metrics, and scale-robust texture (Fig. 6, Fig. 7).

A classifier on DINOv2 embeddings (frozen ViT-S/14, 384 dimensions) separates control and treated with a balanced accuracy of 0.92 at a permutation p = 0.001 [37, 38] (1000 label permutations), i.e. the classes are *objectively distinguishable* in feature space, and this is not overfitting (the null distribution ≈0.50). The difference *survives* linear subtraction of brightness, magnification, and colour (it remains 0.90, p = 0.001), whereas these three proxy measures themselves do not separate the classes (p = 0.79). In the same direction go the dimensionless pattern metrics: nucleus-area fraction +55% (median 0.094 → 0.146), Cliff's δ = +0.38 [39], p = 0.028), structure-tensor coherence +6.4% (a large effect, δ = +0.52, p = 0.003), fractal dimension +12.6% and lacunarity −26.6% (both — directionally). A blind LLM panel, from a single view of a frame, *could not* distinguish the classes (51%, chance level), giving only a weak shift in the same direction; cell colour and size yield no differences.

These readings converge in one direction — in the treated group the pattern is more complex, more ordered, and more "nucleated" — which rules out an artefact of a *single* method. However, all the metrics are computed from the *same* pixels, so this convergence does not protect against a common confound: if the sample batches or sessions differ, all pixel-derived quantities shift together. Critically, the validation was performed *at the frame level*, without a "frame → leaf/plant" annotation: frames of the same sample may fall into both the training and the test part of one fold, whereby both the accuracy and the p are inflated by sample-level leakage (pseudoreplication). Only three measured proxy variables were subtracted — the other imaging confounds (focus, section thickness, eyepiece-edge vignetting, device/session batch) were not controlled; no multiplicity correction was applied, and the nucleus-area fraction becomes marginal after Bonferroni (coherence and nucleus density remain robust). The result is therefore interpreted as a *preliminary "pattern" signal, not proof of a treatment effect*: the sets are reliably distinguishable at the frame level and this does not reduce to the three measured proxy variables, but these data do not permit separating the biology of the exposure from differences between samples/sessions. To move beyond "preliminary", one needs a frame-to-leaf annotation (leave-one-leaf-out) and standardized imaging of control and treated under identical conditions.

### Blind percipient survey (subjective author-model / ECP layer)

The same microscopy set was presented blind to a percipient (denoted percipient E) within the ASRP author model (ECP / percipient navigation) — *subjective impressions*, not a physical measurement. The samples were only numbered; for each one it was required to state whether there had been field exposure ("treated") or not ("control"). Six frames of the green set were assessed (round 1: treated — CH17 with fractal) and five frames of the eyepiece series (round 2).

Against the objective key, one percipient gave 6 of 10 correct "treated/control" assignments (60%; one sample — a blind test with unknown ground truth — was excluded). This is at chance level: a one-sided binomial test gives p ≈ 0.38 (round 1 separately — 3/6). The attribution of a specific channel also did not match the actual exposure (the percipient assigned its "treated" cases to the air channel, whereas the real treatment was CH17 with fractal). The other percipients did not submit responses in this round, so n = 1 and there is no pooled statistic.

Thus, on the current data the percipient layer **does not distinguish treated from control above chance** and is presented solely as a subjective author-model layer for hypothesis generation, not as proof of an effect.

### Why firm conclusions are still premature

The evidential base of the plant part at the present stage does not permit a *confirmatory* conclusion about an effect, still less about per-channel differences: the microscopy pattern signal (above) remains preliminary owing to pseudoreplication, and the growth part carries no evidential weight. In the growth (RCT) part the isolated channels CH19 and CH21 are not represented by separate replicates, and all 13 cells of the planned randomized controlled trial (protocol v8.3, 6 crops, 8 substrates) are empty — a randomized comparison was in fact not conducted. Quantitative measurements and documented growth conditions are absent, as are records of randomization and group allocation. The only comparison, dated 2026-06-04, is a single replicate with an unspecified channel and mould on the control, and the CH17 attribution is not confirmed by a label in the frame. A proper analysis would require a fully populated RCT design with explicit randomization, replicates for each channel, including the missing CH19 and CH21, paired controls under identical conditions, documented sanitary control (exclusion of mould), channel labelling directly in the frame, and quantitative endpoints (germination percentage, height, biomass) with fixed measurement protocols. Until these data are obtained, the plant part should be regarded only as a preliminary observation.

## 6. Synthesis and discussion

Two of the three systems yield real, verifiable numbers, reproduced by methodologically independent tools. In plasma the order CH19 > Control > CH21 is robust to blinding and is confirmed by the correct-selection rate across several language-model architectures and one computer-vision model (Gemini 57.9%, p = 0.027; DINOv2 linear classifier 47.4%, p = 0.15). In yeast, in cycles 2–3, three independent methods — cyto2, occupancy, and blind language-model scoring — consistently rank CH17 as #1 and CH21 as #4 (Spearman ρ = 0.81–0.89), i.e. the signal is not an artefact of a single algorithm. These two aspects we regard as a confirmed, though preliminary, empirical line of work.

The precedent "acceleration ⇒ more advanced stage, deceleration ⇒ delayed" from plasma partly agrees with yeast in sign for CH21, which lies below the control in both plasma and yeast. For CH19 the picture is subtler and honestly divergent between systems: in plasma CH19 reaches lysis, i.e. the advanced end of the cycle, while in yeast it is expectedly neutral in cell number, and its specific morphological hypothesis is not confirmed by the direct test. The cross-system directionality should therefore be considered only partly consistent; reinterpreting it as a single confirmed mechanism would be unwarranted. The plant part stands apart: the growth photo-observations show no effect, whereas a separate *self-reported* biomass pilot (kale +34%, 3/3 replicates; radish −21% measured, or +28% only under the unproven assumption of an inversion) and quantitative epidermis microscopy (the sets are distinguishable by cell-structure pattern at the frame level: DINOv2 92%, permutation p = 0.001; coherence — a large effect, robust to correction; nucleus prominence +55% — marginal after Bonferroni) yield preliminary signals of the same order as the effects in the report's other systems. However, it does not enter the confirmed line on a par with plasma and yeast, and both remain preliminary: biomass — without photographic documentation of the weighing and with n = 3; microscopy — owing to pseudoreplication (validation at the frame level, without a leaf-level annotation), because of which it does not separate the biology of the exposure from differences between samples/sessions. The unifying principle of all three aspects is simple: in the absence of an effect the blinded models would give the chance level, whereas the deviations observed in plasma and the consistent ranks in yeast indicate a reproducible but preliminary cross-system signal.

## 7. Adjacent concepts and scientific context

The detected "pattern" of cell structure is appropriately placed within the established science of pattern formation. The formation of spatial patterns in tissues is described by reaction-diffusion and positional-information models: the Turing mechanism [12], the Gierer–Meinhardt activator–inhibitor scheme [14], and Wolpert's positional information [13]. Such patterns arise without any external "field"; their experimental confirmations — stripes in zebrafish [16], regular vegetation bands [17], a review of mechanisms [15] — come with the honestly acknowledged robustness problem of the models [18]. Here "field" means strictly positional information, not causal action.

The observed pattern complexity is linked, by *geometric analogy*, with aperiodic order: Penrose tilings [19] and quasicrystals (Shechtman et al., Nobel Prize in Chemistry 2011 [20]; [21]); aperiodic order in biological patterns is discussed as a geometric analogy, not as a causal field [22].

The peer-reviewed field closest to the "field → plants/yeast" topic is the bioeffects of weak and low-frequency electromagnetic and magnetic fields: reviews and seed magnetopriming [23, 24], dose-dependent magnetopriming with a controlled design [46, 47], the protective effect of a 14.3 Hz field (a Schumann harmonic) under drought [25]. The literature is honestly contradictory: a systematic review points to the limited nature of the evidential base [26], the only physically plausible mechanism — the radical-pair one, with known quantitative limits [44, 45, 27]: at weak (ELF) fields the upper bound of a radical-pair-mediated biological effect is estimated at a magnitude of the order of 10 ppm or lower [45], which is orders of magnitude below the magnitudes observed here (+83% in yeast, +55% in nuclei), and this scale gap remains unexplained. For yeast the results diverge down to the sign: from no effect [28] and inhibition [29] to a positive response to an ELF field [48, 49]. Established regulatory exposure benchmarks exist for low-frequency fields [50, 51]; however, this exposure cannot be compared with them, since the physical field parameters (intensity, frequency, waveform) are not disclosed — therefore compliance with the standards is not asserted here. The term "hyperbolic field" itself has a correct physical meaning only in hyperbolic metamaterials [30]; the channel designations in the present work are software identifiers, not physics.

Finally, the common popular notions — that "intention", words, or music alter the structure of freezing water, and that "morphic resonance" or a "shape effect" transfers a pattern — have no scientific confirmation and are not used here as evidence: the physics of water's hydrogen bonds rules out long-term "memory" (correlations decay within ~50 fs [31]), the "pyramid effect" is explained by ordinary thermal physics [32], and the morphic-resonance hypothesis has been rejected as failing to meet the criteria of science [33].

## 8. Limitations

Several limitations are fundamental and render the conclusions preliminary. First — small samples: in plasma there are seven donors with complete triplets, in yeast the count rests on two cycles with 100× data, and cycle 1 inverts the sign of the effect. Second — pseudoreplication: in yeast the unit of replication is the experimental cycle, not the individual field, so all per-field p-values are reported solely as descriptive indicators, not as inferential tests. Third — the absence of an independent reference: in plasma there is no haematological biochemistry, in yeast there is neither a viability-staining scale nor an OD600 doubling time, so a biological reference for the image-read scales is lacking. Fourth — imaging confounds: in yeast all methods analyse the same pixels, and a common imaging confound is not excluded, and in the plasma part of the results were obtained at mixed resolution (Mistral 512px versus full resolution for the others). Fifth — label priming: unblinded prompts invert the verdicts, which makes blinding a mandatory condition and at the same time a reminder of the fragility of any unblinded reports. Sixth — the plant part, which has no RCT data, in whose growth part photographs of isolated CH19 and CH21 are absent, and whose only growth replicate is burdened by a mould confounder and an unspecified channel; the quantitative pattern microscopy distinguishes the classes, but at the frame level, without a leaf-level annotation (pseudoreplication) and without standardized imaging, so it remains preliminary and does not separate the biology of the exposure from differences between samples/sessions. Seventh — the closed nature of the emitter: the field physics and the channel semantics are proprietary, the key physical parameters (intensity, frequency, waveform, dose) are not disclosed, so a mechanistic interpretation of the observed effects within the open data is impossible and is deliberately not undertaken, and independent reproduction by an external group from the published data is precluded — this is the principal structural limitation of the work. Eighth — the reading instrument: both the main plasma line and the blind yeast scoring rely on a visual assessment of photographs by language and vision models, which is a proxy, not a biological gold standard; the models themselves change and become obsolete over time, which further limits the reproducibility of the primary result. Ninth — the scale gap: the best-substantiated known mechanism of weak-field action (the radical-pair one) limits plausible effect sizes to magnitudes of the order of 10 ppm or lower [45], whereas the observed effects (+83%, +55%) are orders of magnitude larger; this discrepancy remains unresolved and is an independent reason for caution.

## 9. Conclusion

The combined work records a directional response to the hyperbolic field, consistent across the three systems, but as yet preliminary. In blood plasma a blinded multi-architecture analysis reproduces the coagulation order CH19 > Control > CH21 with a single statistically significant detector (Gemini, p = 0.027). In yeast three independent methods consistently give CH17↑ / CH21↓ in cycles 2–3, while the specific CH19 morphological hypothesis is not confirmed, and cycle 1 inverts the sign. The plant part remains preliminary: the growth photo-observations show no effect, while the self-reported biomass and the quantitative microscopy of the cell-structure pattern (DINOv2 92%, permutation p = 0.001) yield preliminary, non-confirmatory signals — owing to pseudoreplication and uncontrolled imaging they do not isolate the biology of the exposure. This is not proof but a signal requiring an expanded sample, unified imaging protocols, an independent reference, and a fully populated RCT design; the authors' further work will be directed primarily at these four lines. The present article appears in the journal *ASRP.science* as Issue No. 3.

## 10. Ethics and donor consent

The plasma was obtained from seven human donors. At the time of report preparation, the available project documentation contains no records of ethics-committee (IRB) approval or of documented informed donor consent, nor a biosafety protocol for handling blood. We state this plainly and do not claim the existence of an approval that we cannot confirm. Until informed donor consent, ethics-committee approval, and a biosafety protocol are obtained and documented, the plasma line should be regarded with the corresponding caveat.

## 11. Conflict of interest

The authors disclose a conflict of interest: the field-generation system used (FBHFS) is protected by patent application of the Republic of Kazakhstan KZ 2025/1095.1, the rights holder being ASRP LLP (registered as ТОО ПИНР, BIN 240140033296), with which the authors are affiliated. Thus, part of the author team has a proprietary interest in the device underlying the study. This disclosure is made in the interest of transparency and is not an admission of impropriety; to reduce the associated risk of bias, the main evidential line is built on *blinded* analysis, and the unblinded assessments are explicitly flagged as unreliable. At the time of report preparation, application KZ 2025/1095.1 is under examination at Kazpatent (formal examination passed, substantive examination in progress); no patent has been granted on it.

## References

[1] ASRP. *Chrono-Regulatory and Biochronal Therapeutics: A Framework for Temporal Regulation in Human Physiology* — OSF preregistration (a framework preregistration covering the blood-plasma research line). Registered 25 January 2026 (prior to data collection), OSF Preregistration template. Registration: osf.io/gwa9e. DOI: 10.17605/OSF.IO/GWA9E. Caveat: this is a *framework* preregistration, not a hypothesis- and analysis-locked protocol of this specific experiment; in particular, the CH17 channel was discovered a posteriori, so the corresponding part of the analysis is exploratory.

[2] ASRP. *Hyperbolic Field Saccharomyces cerevisiae Study* — OSF preregistration (osf.io/vxkum). Not publicly accessible at the time of report preparation (HTTP 401); cited as a declared but as yet non-public record.

[3] Fractal Biomedical Hyperbolic Field System (FBHFS). Patent of the Republic of Kazakhstan KZ 2025/1095.1, 2025.

[4] ASRP. *LLM Vision Clot Analysis (Report 1)*. Internal ASRP report (direct multimodal image analysis by Claude Opus 4.6), 2026-02-26. GitHub: Blood Plasma Study, report 2026-02-26.

[5] ASRP. *Comparative Multi-Provider LLM Vision Analysis (Report 3, v5.1)*. Internal ASRP report (blinded protocol, full resolution), 2026-03-12. GitHub: Blood Plasma Study, report 2026-03-12.

[6] ASRP. *Dedicated CV/ML Analysis (Report 4)*. Internal ASRP report (zero-shot CLIP, linear classifier on top of DINOv2-large, multi-stage pipeline), 2026-03-14. GitHub: Blood Plasma Study, report 2026-03-14.

[7] ASRP. *Yeast Density Analysis: cyto2 + occupancy + blind LLM scoring*. Internal ASRP report, 2026-06-09. GitHub: S. cerevisiae Study, report 2026-06-09.

[8] Stringer, C., Wang, T., Michaelos, M., & Pachitariu, M. (2021). Cellpose: a generalist algorithm for cellular segmentation. *Nature Methods*, 18, 100–106. 10.1038/s41592-020-01018-x.

[9] Ravi, N. et al. (2024). SAM 2: Segment Anything in Images and Videos. arXiv:2408.00714. arxiv.org/abs/2408.00714.

[10] Oquab, M. et al. (2023). DINOv2: Learning Robust Visual Features without Supervision. arXiv:2304.07193. arxiv.org/abs/2304.07193.

[11] Zhai, X., Mustafa, B., Kolesnikov, A., & Beyer, L. (2023). Sigmoid Loss for Language Image Pre-Training (SigLIP). arXiv:2303.15343. arxiv.org/abs/2303.15343.

[12] Turing, A. M. (1952). The Chemical Basis of Morphogenesis. *Phil. Trans. R. Soc. B*, 237(641), 37–72. 10.1098/rstb.1952.0012.

[13] Wolpert, L. (1969). Positional Information and the Spatial Pattern of Cellular Differentiation. *J. Theor. Biol.*, 25(1), 1–47. 10.1016/S0022-5193(69)80016-0.

[14] Gierer, A., & Meinhardt, H. (1972). A theory of biological pattern formation. *Kybernetik*, 12, 30–39. 10.1007/BF00289234.

[15] Kondo, S., & Miura, T. (2010). Reaction-Diffusion Model as a Framework for Understanding Biological Pattern Formation. *Science*, 329(5999), 1616–1620. 10.1126/science.1179047.

[16] Nakamasu, A. et al. (2009). Interactions between zebrafish pigment cells responsible for the generation of Turing patterns. *PNAS*, 106(21), 8429–8434. 10.1073/pnas.0808622106.

[17] Rietkerk, M. et al. (2004). Self-Organized Patchiness and Catastrophic Shifts in Ecosystems. *Science*, 305(5692), 1926–1929. 10.1126/science.1101867.

[18] Maini, P. K. et al. (2012). Turing's model for biological pattern formation and the robustness problem. *Interface Focus*, 2(4), 487–496. 10.1098/rsfs.2011.0113.

[19] Penrose, R. (1974). The role of aesthetics in pure and applied mathematical research. *Bull. Inst. Math. Appl.*, 10(2), 266–271.

[20] Shechtman, D., Blech, I., Gratias, D., & Cahn, J. W. (1984). Metallic Phase with Long-Range Orientational Order and No Translational Symmetry. *Phys. Rev. Lett.*, 53(20), 1951–1953. 10.1103/PhysRevLett.53.1951.

[21] Levine, D., & Steinhardt, P. J. (1984). Quasicrystals: A New Class of Ordered Structures. *Phys. Rev. Lett.*, 53(26), 2477–2480. 10.1103/PhysRevLett.53.2477.

[22] Maciá-Barber, E. (2022). Aperiodic crystals in biology. *J. Phys.: Condens. Matter*, 34(12), 123001. 10.1088/1361-648X/ac443d.

[23] Sarraf, M. et al. (2020). Magnetic Field Applications in Plants: An Overview. *Plants (MDPI)*, 9(9), 1139. 10.3390/plants9091139.

[24] Sarraf, M. et al. (2021). Effect of Magnetopriming on Photosynthetic Performance. *Int. J. Mol. Sci.*, 22(17), 9353. 10.3390/ijms22179353.

[25] Mshenskaya, N. S. et al. (2023). The Effect of an Extremely Low-Frequency Electromagnetic Field on the Drought Sensitivity of Wheat. *Plants*, 12(4), 826. 10.3390/plants12040826.

[26] Driessen, S. et al. (2020). Biological and health-related effects of weak static magnetic fields (≤1 mT) in humans and vertebrates: A systematic review. *PLoS ONE*, 15(6), e0230038. 10.1371/journal.pone.0230038.

[27] Krylov, V. V. (2025). Biological effects of weak magnetic fields and the radical-pair mechanism. *Biological Reviews* (early view; no volume/pages assigned). 10.1111/brv.70108.

[28] Anton-Leberre, V. et al. (2010). Exposure to high static or pulsed magnetic fields does not affect cellular processes in the yeast *Saccharomyces cerevisiae*. *Bioelectromagnetics*, 31(1), 28–38. 10.1002/bem.20523.

[29] Novák, J. et al. (2007). Effects of low-frequency magnetic fields on the viability of yeast *Saccharomyces cerevisiae*. *Bioelectrochemistry*, 70(1), 115–121. 10.1016/j.bioelechem.2006.03.029.

[30] Yusupov, I. et al. (2020). Efficient radiational outcoupling of electromagnetic energy from hyperbolic metamaterial resonators. *Scientific Reports*, 10, 21854. 10.1038/s41598-020-78981-0.

[31] Cowan, M. L. et al. (2005). Ultrafast memory loss and energy redistribution in the hydrogen bond network of liquid H₂O. *Nature*, 434(7030), 199–202. 10.1038/nature03383.

[32] Ivanitskii, G. R., & Narimanov, A. A. (2002). Explanation for the pyramid effect. *Biofizika*, 47(5), 945–954. PMID 12397971.

[33] Maddox, J. (1981). A book for burning? *Nature*, 293(5830), 245–246.

[34] Hurlbert, S. H. (1984). Pseudoreplication and the Design of Ecological Field Experiments. *Ecological Monographs*, 54(2), 187–211. 10.2307/1942661.

[35] Holman, L., Head, M. L., Lanfear, R., & Jennions, M. D. (2015). Evidence of Experimental Bias in the Life Sciences: Why We Need Blind Data Recording. *PLoS Biology*, 13(7), e1002190. 10.1371/journal.pbio.1002190.

[36] MacCoun, R., & Perlmutter, S. (2015). Blind Analysis: Hide Results to Seek the Truth. *Nature*, 526(7572), 187–189. 10.1038/526187a.

[37] Ernst, M. D. (2004). Permutation Methods: A Basis for Exact Inference. *Statistical Science*, 19(4), 676–685. 10.1214/088342304000000396.

[38] Good, P. I. (1994). *Permutation Tests* (Springer Series in Statistics). Springer. 10.1007/978-1-4757-2346-5.

[39] Cliff, N. (1993). Dominance Statistics: Ordinal Analyses to Answer Ordinal Questions. *Psychological Bulletin*, 114(3), 494–509. 10.1037/0033-2909.114.3.494.

[40] Weisel, J. W., & Litvinov, R. I. (2017). Fibrin Formation, Structure and Properties. *Subcellular Biochemistry*, 82, 405–456. 10.1007/978-3-319-49674-0_13.

[41] Pieters, M., & Wolberg, A. S. (2019). Fibrinogen and fibrin: An illustrated review. *Research and Practice in Thrombosis and Haemostasis*, 3(2), 161–172. 10.1002/rth2.12191.

[42] Olivares-Marin, I. K., González-Hernández, J. C., Regalado-Gonzalez, C., & Madrigal-Perez, L. A. (2018). *Saccharomyces cerevisiae* Exponential Growth Kinetics in Batch Culture to Analyze Respiratory and Fermentative Metabolism. *Journal of Visualized Experiments*, 139, e58192. 10.3791/58192.

[43] du Jardin, P. (2015). Plant biostimulants: Definition, concept, main categories and regulation. *Scientia Horticulturae*, 196, 3–14. 10.1016/j.scienta.2015.09.021.

[44] Hore, P. J., & Mouritsen, H. (2016). The Radical-Pair Mechanism of Magnetoreception. *Annual Review of Biophysics*, 45, 299–344. 10.1146/annurev-biophys-032116-094545.

[45] Hore, P. J. (2019). Upper bound on the biological effects of 50/60 Hz magnetic fields mediated by radical pairs. *eLife*, 8, e44179. 10.7554/eLife.44179.

[46] Shine, M. B., Guruprasad, K. N., & Anand, A. (2011). Enhancement of germination, growth, and photosynthesis in soybean by pre-treatment of seeds with magnetic field. *Bioelectromagnetics*, 32(6), 474–484. 10.1002/bem.20656.

[47] Baghel, L., Kataria, S., & Guruprasad, K. N. (2016). Static magnetic field treatment of seeds improves carbon and nitrogen metabolism under salinity stress in soybean. *Bioelectromagnetics*, 37(7), 455–470. 10.1002/bem.21988.

[48] Perez, V. H. et al. (2007). Influence of low-frequency electromagnetic fields on ethanol production by *Saccharomyces cerevisiae*. *Biotechnology Progress*, 23(5), 1091–1094. 10.1021/bp070078k.

[49] de Andrade, C. M. et al. (2021). Increases of bioethanol productivity by *S. cerevisiae* in unconventional bioreactor under ELF-magnetic field. *Renewable Energy*, 169, 836–842. 10.1016/j.renene.2021.01.074.

[50] ICNIRP (2010). Guidelines for Limiting Exposure to Time-Varying Electric and Magnetic Fields (1 Hz to 100 kHz). *Health Physics*, 99(6), 818–836. icnirp.org/cms/upload/publications/ICNIRPLFgdl.pdf.

[51] World Health Organization (2007). *Extremely Low Frequency Fields*. Environmental Health Criteria 238. WHO, Geneva. ISBN 978-92-4-157238-5.

[52] Zhang, S. et al. (2023). BiomedCLIP: a multimodal biomedical foundation model pretrained from fifteen million scientific image-text pairs. arXiv:2303.00915. arxiv.org/abs/2303.00915.

[53] Haralick, R. M., Shanmugam, K., & Dinstein, I. (1973). Textural Features for Image Classification. *IEEE Transactions on Systems, Man, and Cybernetics*, SMC-3(6), 610–621. 10.1109/TSMC.1973.4309314.
