# Web UI: full checklist (for Claude builders)

Use this with the short rules in SKILL.md. Work in this order: find what exists, build the structure, add states, then check.

## 1. Find what exists
Read the repo's templates, stylesheets and components. Note the type scale, spacing scale, colors and component names, and reuse them. A new page should look like it belongs to the product.

## 2. Structure and semantics
- One `main`, landmarks (`header`, `nav`, `footer`), headings in order without skipping levels.
- Lists are `ul`/`ol`; data is `table` with `th scope`; buttons submit or act, links navigate.
- Use native controls (`select`, `input type=date`, `details`) before custom widgets. A custom widget needs a role, name, state and full keyboard support.

## 3. Forms
- Label every control (visible `label for`), group related fields with `fieldset`/`legend`.
- Correct `type`, `inputmode`, `name`, `autocomplete`; mark required fields; do not use placeholder as label.
- Validate on submit and on blur; show the message beside the field, connect it with `aria-describedby`, move focus to the first error.
- Keep the submit button enabled until the request starts; show progress; prevent double submit.

## 4. States and content
- Loading (skeleton or spinner with text), empty (explain and offer the next action), error (what failed and how to retry), partial, and filled.
- Long strings wrap or truncate with a title; numbers use tabular figures in tables; dates and numbers respect locale.

## 5. Layout
- Mobile first; breakpoints from content, not devices. Test 320, 768 and 1280 widths.
- Use CSS grid or flex with gaps, `min()`/`clamp()` for fluid type; avoid fixed pixel heights.
- Reserve image space (`width`, `height` or `aspect-ratio`); lazy-load below the fold; preload only the hero.

## 6. Motion and feedback
- One purposeful motion per interaction, 150-300 ms, ease-out. Only `transform` and `opacity`. Wrap in `@media (prefers-reduced-motion: no-preference)`.

## 7. Look
- Choose a direction that fits the existing product. Typography and spacing do most of the work: a clear scale, generous separation between groups, tight grouping inside them.
- Avoid the generic defaults: identical card grids, gradient headline text, glassy blur used as decoration, a colored stripe on one side of a box, emoji as icons, hero-metric templates.

## 8. Prove it without eyes
- Render the page in a test and assert landmarks, roles, labels and key text.
- Add an HTTP smoke test (status 200, expected title). If the repo has Playwright, add one flow test with role-based selectors.
- Run the repo's linters and any accessibility check it has.
- In the final note list what you could not check (visual polish, real device, screen reader).
