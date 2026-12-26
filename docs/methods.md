# Evidence, reproducibility and limits

## Sampling frame

This release follows the [reference collection at 75746d2](https://github.com/Jackksonns/MCM-ICM-Outstanding-Papers/tree/75746d23a76b10e6e2a7c37eaafddc00bb96ccd5), [a second collection](https://github.com/Zhangxzhang20/MCM-ICM2025/tree/4304c3d11e9fce3d226eab511d6c2bebc8510280), university copies, team releases and public COMAP materials. Every one of the 403 reference papers enters the study. There are 92 additional manuscripts from the second collection, five from Duke and 12 publicly released Finalists. The [copy manifest](../data/papers.csv) records the exact upstream path and byte digest. The [source manifest](../data/sources.csv) identifies 286 research inputs, including alternative copies, prompts, data, results, commentary and indexes. A catalog entry records discovery and provenance. Only indexed extracts have been coded as commentary.

Use year, problem and team together. Reconcile the topic and internal number with the result list. In the reference collection the 17 papers under 2013 match 2012. The INFORMS recipient 39160 is a Finalist. Its second appearance elsewhere contributes no extra observation. A copy labeled B-18 Successful has headers for 28 and the 2004 A topic. The result for 28 is Meritorious. Five comparison papers filed under 2016 match 2015. For three early unnumbered copies the manifest explains a title and institution or special-award join. The five earliest Duke manuscripts use the university list and historical awards. Copies can differ from the originally submitted files.

The [roster](../data/roster.csv) deduplicates multiple prizes to the same team within a problem. There are 577 listed O teams in the available 2004–26 reports. The manuscript set covers 463, with five earlier O manuscripts outside that frame. [Every gap](../results/gaps.csv) carries the results document and physical page. For 2010–25 the count is **444 of 458**. Twelve gaps belong to 2013, plus 2016F-52854 and 2018C-93324. All 41 listed 2026 teams remain outside the manuscript sample. A missing copy might be available elsewhere. The early years are particularly sparse. Historical completeness before 2004 is unknown.

**Separate versions.** [Editions](../data/editions) contain 23 journal articles from 2000–02, two companion abstracts and eight 2013 preview images. Match article by institution and adviser against the results page and use printed numbers when available. Three preview matches rely on the index and filename. Physical pages count from the beginning of the source PDF, including front matter. The first and last delimit an article's slot, which may contain a blank verso. Edited introductions cannot establish the original summary. Abstracts get only opening scores. Five items overlap manuscripts. The 20 additional journal teams and eight preview-only teams stay outside all manuscript statistics. There are 103 briefs, including 2001 A and 2002 A from journal work and 2009 B with commentary only. Some briefs cover several versions. The locators are relative to the linked problem document or its named HTML section.

## Two readings

1. Read the prompt against each available manuscript. Inspect its opening, selected body evidence and relevant conclusions or deliverables, seeking a consequential comparison, a specific observation and a question that could change what is written. Code the primary function and three scores with the [codebook](codebook.md). These are targeted readings with extracted text, OCR and selective page inspection. They do not certify every line or computation.
2. Use a deterministic sampling rule for a second, rendered-page reading of page one and one later page for all 512 copies. Preserve misses. The [visual protocol](visual-protocol.md) fixes page scale, display selection and rating levels. Text extraction only assists selection and navigation. The frozen selections have 503 initial caption matches, two inline matches and seven positional fallbacks.
3. Compare the first score and the second payoff classification. Their definitions differ. [18 review flags](../results/review.csv) preserve possible disagreements across both awards and passes, including a verbal finding after an initial plan-only reading. The main numerical opening results use the second pass. A correction on 2006A-783 recognizes the abstract below introductory material. An arithmetic discrepancy noticed by the researcher in 2018D-78826 does not count as a caution by the authors.
4. Keep signed, attributed comments separate from the researcher's suggestions. Split at the level of a connected point with a role, location, evaluative direction and primary theme. A dash means no single linked paper. Read criticism in its context. Sources include journal copies on university sites and mirrored reports, including 2023 D in a longer teaching document. The [2019 notes](../data/provisional) are attributed materials on a third-party mirror with uncertain authentication. They are excluded from commentary totals.

The same AI researcher made both passes, with access to award labels. No independent agreement estimate is available. Selection of an interesting body passage favors strong examples. Visual scaling, OCR errors, archive overlays and incomplete covers affect the records. No missing score becomes zero. Preserve disagreements and competing interpretations in future independent coding.

## Statistics

One row per manuscript. [Cases](../results/cases.csv) join award and source metadata, prompt family, primary reading and page ratings. [Distribution](../results/distribution.csv) tabulates observed levels only. Groups other than `award` contain Outstanding manuscripts only. Missing denominators vary by measure. Periods are descriptive bins. A problem is a year and letter, including any special contest designations. The grouping by family is interpretive.

The contrasts estimate a difference of proportions in percentage points. Compute the pooled difference on all eligible copies, then the difference in each exact problem with both groups present. Average these latter differences equally. Pooled and matched estimates differ both in weighting and in eligible tasks. The leave-one-problem range is a diagnostic for dependence on a single problem. It has no confidence level. The analysis is exploratory, with related comparisons and no random sampling model.

| Indicator in results | Definition |
|---|---|
| hook, emphasis | Hook title, or any of emphasis, blocks and display in the summary body respectively |
| numerical, contrast | Numerical level or contrast, or contrast alone |
| caution, boundary, visible_limit | Page-one caution, primary boundary story, B2 respectively |
| multi, key, clear | Joint or panel comparison, caption ≥2, decoding 2 |
| interpret, specific | Local link ≥2, or link 3 |
| Outstanding | O vs every other available award, or only Finalists under `Finalist_only` |

For each row `a` is exposed and `b` unexposed. The first nine feature pairs use O copies only. `text_front` excludes selected OCR first pages even for body displays. `no_2018` tests sensitivity to a single archive year. `2010-25` drops the sparsest early years. `blocks.csv` gives all four cell counts per contributing problem. No preference or effect on winning is identified.

## Reproduce

From the repository root, Python 3.11 or later suffices for the main study and JSON retrieval.

```sh
python scripts/study.py
python scripts/query.py 2012B-13955
python scripts/query.py --family policy --negative
python scripts/query.py 2025 --story audit --award Outstanding
```

Each JSON line has one brief, matching copies, observations, version-specific readings, scope-wide comments and source links. The linked paper field identifies specific praise or criticism. A scope-wide comment can refer to another team. Preserve IDs and pages when passing a result to an LLM.

The optional source workflow requires access to the originals under their providers' terms. Fetch only the needed prefixes. Files stay in `.cache`. Both the digest and name must match before use. The two ZIP members in the source ledger refer to the inner PDF. HTML and mirrors may change. Failure to match a digest calls for a separate version, not silent substitution. No paywall credentials are used.

```sh
python scripts/fetch.py sources attachment/
python scripts/fetch.py sources attachment/ --check
python scripts/fetch.py sources results/
python scripts/roster.py .cache/sources/results --out .cache/roster.csv
python scripts/fetch.py papers 2012B-13955
python scripts/sample.py --render --prefix 2012B-13955
```

For a full extraction use `python scripts/fetch.py papers all`. Install Poppler for `pdftoppm` and the following Python packages. The local run used Python 3.13.1, PyMuPDF 1.26.0 and NumPy 2.2.5. Put [the English trained data](https://github.com/tesseract-ocr/tessdata_fast/blob/4.1.0/eng.traineddata) in `.cache/tessdata`, SHA-256 `7d4322bd2a7749724879683fc3912cb542f19906c83bcc1a52132556427170b2`.

```sh
python -m pip install PyMuPDF==1.26.0 numpy==2.2.5
python scripts/extract.py .cache/papers
python scripts/ocr.py .cache/papers --tessdata .cache/tessdata
python scripts/sample.py --refresh
python scripts/sample.py --render
git diff -- data/sample.csv
```

These commands rebuild the sample and local renderings. The extraction keeps the original and OCR layers separately. Low-letter or garbled pages trigger OCR. The longer text wins unless the embedded layer is garbled. Of 13,582 pages, 3,088 use OCR including 118 first pages. Text normalization can damage notation. Always inspect the rendered original before resolving a numerical dispute. The 36 dpi ink and color diagnostics in the private cache include all archive marks. They are excluded from claims about style.

Run individual experiments as documented in [the case index](../examples/README.md). Some need the attachments above and NumPy. Several perform fresh tests on supplied data or explicit artificial examples. Their assumptions and targets are local. A reproducible calculation can still be a poor model of the world.

## Extend

Add a source and digest, check the year, problem and number against a result entry, and retain any conflicting archive label. Add the brief if absent. Write one independent reading with physical pages. Compute the sample with the same rule, render both pages and add the yearly view. Append commentary only with role and locator. Keep reprints and previews under editions. Rebuild tables and inspect changed denominators, flags and counterexamples. Refresh this release narrative separately if the cohort changes.
