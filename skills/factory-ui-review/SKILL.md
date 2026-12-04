---
name: factory-ui-review
description: "A checklist for the Claude reviewer when a diff changes a user interface: accessibility, focus, forms, states, responsive layout, motion, copy, generic-looking patterns, and whether tests prove the page works. Use when the branch touches HTML, CSS, JS/TS UI code or templates."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.1.0"
  kind: reviewer
  role: reviewer
  sources: web-interface-guidelines, impeccable
---

## UI review checklist (read-only; report as `file:line` findings)
Check only the UI code the branch changed. Accessibility defects that block use are MAJOR; the rest are MINOR unless the card sets a UI acceptance criterion.

**Accessibility (MAJOR when missing)**
- Clickable `div` or `span` instead of `button`/`a`; links used as buttons and the reverse.
- Inputs without a label; icon-only buttons without `aria-label`; images without `alt`.
- Focus removed with no visible replacement; custom widgets without keyboard handling; a modal that does not trap or restore focus.
- Color-only meaning; text below 4.5:1 contrast; headings out of order; missing page `title` or `lang`.

**Forms and states**
- Wrong `type`, missing `name` or `autocomplete`; paste blocked; errors shown away from the field or without a fix.
- A view with no loading, empty or error state; no handling of long text or of zero, one and many items.

**Layout and motion**
- Fixed widths, horizontal scroll under 320px, images without width and height, content jumping on load.
- `transition: all`, animation of layout properties, no `prefers-reduced-motion` handling.

**Copy and look**
- Buttons that do not say what they do; errors with no next step; placeholder text left in.
- Generic patterns: repeated icon-heading-text card grids, gradient text, decorative blur, one-sided colored borders, emoji used as icons; styles that ignore the existing design tokens.

**Evidence**
- The builder cannot see the screen. Look for tests that render the page, assert roles and labels, and a smoke check that the page loads. Missing UI tests for a UI card is MAJOR. Do not ask for screenshots.

Report each finding as `SEVERITY file:line - problem - fix`, terse; no praise, no restating the code.
