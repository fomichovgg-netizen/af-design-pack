# Visual QA rubric

Score only against the requested output and evidence available. Each section is graded 0–4: 0 missing or unusable, 1 materially broken, 2 inconsistent but usable, 3 meets brief with minor gaps, 4 clear and verified. Do not silently score NOT RUN as successful.

| Area | Weight | What earns a 4 |
| --- | ---: | --- |
| Brief and information | 25 | Real task, actual facts, no invented proof, important content and actions visible |
| Composition | 20 | Purposeful hierarchy, alignment, proportion, controlled spacing, meaningful visual signature |
| System consistency | 15 | Coherent typography, palette, token roles, icons, image treatment |
| Responsive resilience | 15 | Actual supported widths and demanding content behave correctly |
| Accessibility and interaction | 15 | Focus, keyboard operation, contrast, applicable states and reduced motion verified |
| Production evidence | 10 | Actual artifact opened, screenshots/behavior recorded, limitations stated |

Weighted score = sum of weight × grade / 4 across evaluated sections, reported with the evaluated weight denominator. Example: 70 points out of 85 possible evaluated weight is 82%, plus 15 points **NOT RUN**; do not report 82% as full coverage.

## Blockers override a score

A wrong deliverable, fabricated claim, unreadable content, missing essential task path, data loss, broken primary action, unsafe external request, or unreviewed consequential change blocks release until corrected or consciously accepted by the user. For ordinary polish, keep low-severity aesthetic improvements separate.

## Review receipt

```text
Artifact and revision:
Device/viewport/format:
Primary task tested:
Checks passed (with evidence):
Failed/blocking checks:
Not applicable:
Not run and why:
Recommended next change:
```

A sample rubric is not a certification. Verify the actual artifact, not screenshots from unrelated work.
