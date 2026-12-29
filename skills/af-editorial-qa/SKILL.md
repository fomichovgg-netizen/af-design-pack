---
name: af-editorial-qa
description: Draft, edit and quality-check audience-facing text, reports, PDF documents and slide decks in English or Russian. Use for accurate natural copy, preserving voice and facts, or checking a final document's visual quality. Not an AI-authorship detector, translation development framework or unrelated code review.
---

# AF Editorial QA

## Read the audience and source

Determine the reader, purpose, output format and register. Separate verified facts, stated estimates, fictional examples and missing facts. Do not turn an estimate into a confirmed result. When the task is editing, preserve the original meaning, degree of certainty and the author's voice.

For drafting and editing, use the [editorial guide](references/editorial.md). It distinguishes writing from reviewing, covers practical Russian-language details and focuses on evidence, not forbidden-word lists.

## Artifact-specific release

For documents, PDFs and slide decks, use [document release QA](references/document-release.md). Confirm the content, page/slide dimensions, typography, tables/charts, visual hierarchy, cropping and text readability. Render the actual deliverable and inspect all pages or slides before claiming visual QA; do not claim a test you could not run.

Use the format's existing layout and tools when present. Do not create a needless restyle, remove required sections, add filler pages, introduce external fonts/assets, or invent numerical claims. If the user asks for an isolated rewrite, return only the requested text.

## Deliver appropriately

Keep the output complete, concise where the format calls for it, and aligned with the user's brief. Label synthetic examples in public work. If evidence is insufficient, clearly separate the uncertainty or ask for the missing fact rather than filling gaps with false specifics. Report only relevant verified QA results and meaningful limitations.