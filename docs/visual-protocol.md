# A second reading at page scale

This pass asks what a reader can recover in two short stops. It uses the same researcher and copies as the first [reading](codebook.md). The page list was fixed **after** the first readings, **before** coding the second pass. This is a check against selectively seeking impressive evidence. It is neither a blind replication nor a study of judges' eye movements.

## Where to look

See [sample.csv](../data/sample.csv) and [sample.py](../scripts/sample.py). The opening is always physical page 1. For 2021 onward take a span of at most 25 pages to limit the influence of extra material. Use the whole copy in earlier years. In pages 4 through span minus one, take the page closest to 60% of the span with a line beginning with a recognized figure or table term and a number. Ties go to the earlier page. Failing that take a page with an inline match, then the nearest page by position. OCR, a references list, or a sentence starting with a figure number can fool this rule. Keep the selected page even when it has no picture.

Both views are Poppler PNGs scaled to 940 pixels on the long side, viewed as whole pages. Embedded scans, reprints, substituted fonts, overlaid archive marks and display scaling can affect the reading. Use a larger view when checking an ambiguous label. Score the difficulty at the original size. We do not infer the judges' viewing device or the appearance of a lost original. No full-page reproductions are redistributed.

## Opening fields in `data/views`

Take the strongest cue in the **body** of a standalone opening. Ignore the mandatory summary header, running heads, keywords, decorative borders and archive marks. A title and paragraphs alone count as plain. For a cover, contents, continuation of an earlier paper, or opening section with no discernible standalone summary, use `missing` with no payoff, caution or reuse score. A self-contained synopsis can lack a printed Summary heading.

| Field | Levels |
|---|---|
| `title` | `none` no distinct title, `topic` literal subject or method, `hook` question, joke, image, coined phrase or other distinctive hook, `claim` conclusion or explicit advice in title. Ignore generic contest labels. |
| `layout` | `plain` prose, `emphasis` selective highlighting such as bold or italics within the prose, `blocks` lists, subheads or separate labeled parts, `display` visual, table or formula set apart from prose, `missing`. When cues coexist take the last applicable level. |
| `payoff` | `plan` no finding, `verbal` a finding or choice without a numerical output, `level` a numerical result, `contrast` a numerical change, ratio against a reference, gap or comparable pair on the same outcome. Input counts, years of data, task numbers and figure references alone do not qualify. A lone forecast, probability, error metric or interval counts as level. |
| `caution` | 1 if a reader sees an adverse consequence, explicit trade-off, exception, failure, quantitative uncertainty range for a finding, or concrete limit to an inference on this page. General problem difficulty, input scenarios alone, generic claims to have checked robustness or a heading for limitations earn 0. |
| `reuse` | 1 when a specific earlier output or model explicitly travels into a new task, decision, extension or comparison. A repeated subject, a list of methods or a generic statement that analysis supports advice earns 0. A visible handoff is a modest claim, independent of its validity. |
| `opening` | Short retrieval clue or editorial observation tied to page 1. |

Payoff here separates numerical levels from changes. First-pass O also rewards named actions. Keep the fields distinct. In particular an actionable decision in words may score O2 and `verbal`.

## Display fields

Use the **first substantive display in reading order on the selected page**, even if a later object triggered the match. Ignore logos, prose, standalone equations, listings of code and running heads. Count a data table, an uncaptioned diagram or a continuation of a display. Treat a common set of panels as one object when they share a caption, enclosing frame or clear combined title. A second independently captioned chart gets no credit for improving the first. For mixed objects use the leading or dominant encoding. Read across the rest of the page for interpretation. Do not turn to the previous or following page to raise the rating.

| Field | Levels |
|---|---|
| `object` | Figure or table locator, or brief description if unnumbered. |
| `kind` | `table`, `line` (includes connected trajectories and area curves), `bar`, `point` (includes scatter and bubbles), `surface` (includes contours and 3D meshes), `map`, `matrix` (including heat maps), `diagram` (includes networks, geometry and flow), `share` (pie or ring), `distribution` (includes histograms and box plots), `image`, `other`, `none`. |
| `comparison` | `single` one series or object, `joint` directly comparable categories, cases or series in one frame or table, `panels` separate comparable panels in one display. Multiple points on one curve and multiple steps in a process count as single. Different cases in matched table rows count as joint. |
| `caption` | 0 no substantive caption or plot title, 1 names the object or variables, 2 also fixes a comparison, condition or reading key, 3 states a finding. Count a title inside the display. Ignore an isolated number. |
| `decode` | 2 essential mapping recoverable at page scale, 1 a visible pattern or structure with a key obstacle such as tiny axes, indistinguishable colors or an unexplained code, 0 the encoding or content is largely inaccessible. This is an editorial judgment at a particular scale. |
| `link` | 0 no local explanation beyond a passing mention, 1 purpose, construction, labels or setup stated, 2 substantive interpretation or directional conclusion, 3 a specific magnitude, threshold or exact choice explained through the display. Use nearby prose or an interpretive caption. Bare cell values earn no interpretation credit. |
| `observation`, `revision` | A visible feature and a way to make the reader's job easier. A requested addition may already occur on a different page. |

A dash denotes missing or inapplicable. A missed display has kind `none`, no comparison or ratings and a note on what the page actually contains. Distinguish the fraction of pages with a display from the conditional distribution of qualities among displays. A map is often harder to label at this scale than a small table. Compare like with like before explaining differences.
