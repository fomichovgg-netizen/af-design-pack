# Accessibility and layout checklist

Use only the applicable items. Mark each PASS, FAIL, NOT APPLICABLE, or NOT RUN, and include observable evidence for important checks. This is a practical release checklist, not a compliance certificate.

## Structure and navigation

- [ ] A real page title, logical landmark structure and headings in reading order.
- [ ] Use links for navigation, buttons for actions, programmatically associated labels for inputs; icon-only controls have names.
- [ ] Every actionable control works with keyboard, with predictable Tab order and visible focus.
- [ ] A modal traps focus only while open, closes by an appropriate keyboard action, and restores focus.
- [ ] Loading, error, validation and status messages are conveyed in text and to appropriate assistive technology where relevant.
- [ ] A destructive or irreversible action has the intended review/confirmation or undo path.

## Legibility

- [ ] Normal text contrast target: at least 4.5:1; large text: at least 3:1. Meaningful control boundaries, icons or focus indicators should be distinguishable against their backgrounds.
- [ ] Color is not the sole signal for selected, invalid, positive, warning or negative states.
- [ ] Text survives browser zoom and larger system text; no clipped labels, inaccessible tooltips, or truncated critical information.
- [ ] Decorative images use suitable empty alternative text; informative images describe their relevant content.
- [ ] Responsive tap/click targets are comfortably spaced. Prefer 44 CSS px for important touch targets where feasible.

## Layout and responsive behavior

- [ ] Inspect 390, 768 and 1440 CSS px, plus the narrowest width that the product supports.
- [ ] No whole-page horizontal scrolling, unintended overlap, fixed panels covering content, or clipped dialogs.
- [ ] Intentional table or carousel scrolling has clear affordance and does not obscure keyboard focus.
- [ ] Use consistent spacing, logical content order and clear visual hierarchy; responsive layouts need not be scaled desktop layouts.
- [ ] Images preserve proportions, reserve space, and load or fall back without broken layout.
- [ ] Test empty data, long strings, missing images, errors, slow loading and very large values.

## Motion and browser behavior

- [ ] Reduced-motion preference removes nonessential animation without removing feedback.
- [ ] Keyboard, pointer and touch paths are checked independently when supported.
- [ ] Back/forward navigation and refresh preserve or reset state exactly as specified.
- [ ] Test normal and reduced-motion views; test actual light/dark theme combinations separately.
- [ ] Check the console and network panel for relevant errors or unintended requests, if the task permits local browser inspection.

For deeper standards, consult the official [WCAG 2.2 specification](https://www.w3.org/TR/WCAG22/). A contrast calculator or static checker does not replace keyboard and assistive-technology testing.