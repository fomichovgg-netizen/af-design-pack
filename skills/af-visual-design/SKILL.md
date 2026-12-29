---
name: af-visual-design
description: Design or review visual interfaces, responsive pages, dashboards, design systems and premium product layouts with practical accessibility and evidence-based QA. Use for intentional visual direction, refinement, UI design critique or design tokens. Not for unrelated functional fixes or prose-only editing.
---

# AF Visual Design

## Start with the deliverable

Identify the reader or user, the task they must complete, what exists, and the required fidelity. A new marketing page can be expressive; a frequently used operational screen should emphasize legibility and task speed. Never assume black-and-silver is required just because this pack contains those tokens.

Read the brief and current project design system first. Maintain approved branding and behavior unless the request changes them. Open the actual output at supported widths before claiming it looks or works well.

## Choose the scope

- **Build:** define a specific visual direction from the real product and its audience. Compose the task path, then build real states. Use a reusable token system where useful.
- **Refine:** identify what weakens an existing design, keep its sound choices, and fix only the relevant layer.
- **Review:** report distinct, verifiable problems tied to the artifact. Do not edit unless asked.

Use [design workflow](references/design-workflow.md) for composition, hierarchy and material direction. For a new black-and-silver prototype, [tokens.json](assets/tokens.json) and [tokens.css](assets/tokens.css) provide a consistent optional starting palette, spacing, typography, focus and motion values. Do not apply a starter palette over an established brand.

## Release gate

- Content matches the brief; examples and simulated results are labeled.
- Layout, focus, contrast and states work at meaningful viewport sizes.
- Motion communicates a transition or response, with reduced-motion treatment.
- Check normal content, long and empty content, error/loading states, and keyboard navigation. Capture the build itself, not just a design mockup.
- Apply the [accessibility/layout checklist](references/accessibility-layout.md) and [visual QA rubric](references/visual-qa-rubric.md). Record the actual evidence, plus checks that were unavailable.
- Use project-native tools; if they are unavailable, state the limitation. This instruction-only skill requires no third-party installation, external data transfer, scanner, or background task.

Deliver the requested artifact with a concise QA summary when useful. Never imply that a static screenshot proves interactive behavior, or that a rendered video frame rate proves runtime performance.