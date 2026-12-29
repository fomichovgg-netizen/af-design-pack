# Design workflow

## 1. Direction before decoration

Write a short internal brief: the primary task, audience, required information, existing design constraints, and one specific visual signature relevant to the product. A signature might be an annotated material sample for a fabric configurator, a precise timeline for an editor, or an expandable decision trail for a support workflow. Avoid creating decoration merely because a pattern is fashionable.

A visual solution should be recognizable from its content even with the logo hidden. Useful evidence is stronger than generic adjectives: an actual feature preview, truthful screenshot, quantified result with a source, or a concrete workflow.

## 2. Composition and hierarchy

- Give the first screen one strongest region and an obvious next action. Use scale, contrast, whitespace and alignment together; don't make every item equally large.
- Put related information together. Use a divider or container for a real boundary, not for every line of text.
- Distinguish metric cards that answer a question from informational figures that fit in a header or table.
- Prefer purposeful images or visuals over generic decorative imagery; preserve subject geometry, crop and natural proportions.
- Use one coherent icon language, image treatment and spacing system. Deep shadows and gradients need a reason; avoid decorative effects that obscure content.
- Marketing or art can intentionally break the grid and type scale; application screens must remain familiar enough to scan and use.

## 3. Token discipline

Start with the project's system; set semantic roles before literal values. Text, muted text, surface, border and interactive accent should explain their roles. Define semantic success, warning and error states independently from the accent; do not rely solely on color. Test all actual foreground/background pairings.

The supplied dark palette is an optional low-noise black-and-silver system: near-black background, separate dark surfaces, neutral cold typography, restrained blue-silver accent and qualified semantic colors. Its contrast pairs are validated by the package validator; actual rendered combinations remain your responsibility. Use different palettes when the brief warrants them.

## 4. Data and product states

Use real data or explicitly labeled synthetic data. Never invent business metrics, testimonials, awards, discounts, performance or client names to fill a design. Every applicable action and asynchronous surface needs a useful state: idle, loading, success, empty, error, disabled, permission denied or offline where relevant. Empty states say what the screen is for and offer an actual available next action.

Design with the most demanding plausible values: long names, translated labels, missing media, large numbers, negatives, zero items, network failures, and slowly arriving data. Keep actions and status discoverable across widths.

## 5. Motion and interaction

Treat motion as information. Short feedback can direct attention or confirm a state change. Keep repeated navigation fast. Avoid loops, entrance animation on every item, parallax or animated glass without a purpose. Honor reduced motion; do not hide functionality when animation is disabled. A render at 60 fps is an encoded output property, not evidence that an interactive screen runs at that rate.

## 6. Review

Use the real artifact and compare it to its explicit brief. Take representative desktop, tablet and phone captures, including key states and both themes if supported. Check the first five seconds of comprehension, alignment, typography, image scale, edge/crop behavior, contrast, real content and next action. If practical, a reviewer unfamiliar with the build can test it from the brief alone. Confirm any finding before redesigning. Small changes have small review scopes; full product redesigns need deeper tests.