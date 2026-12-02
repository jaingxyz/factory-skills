---
name: factory-ui-web
description: "Build or change web user interfaces (HTML, CSS, JS/TS components, dashboards, forms, landing pages) so they are accessible, responsive, keyboard-usable and verified without a screen. Use when a card touches UI files or pages a person will look at in a browser."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.0.2"
  kind: spoke
  role: builder
  sources: web-interface-guidelines, agent-skills-addy, impeccable, claude-frontend-design
  trigger-keywords: (?<!\w)(?:ui|frontend|front-end|css|html|react|vue|svelte|tailwind|web ?page|web ?app|dashboard|stylesheet|responsive|accessib\w*|landing page)(?!\w)
  trigger-files: \.(tsx|jsx|vue|svelte|css|scss|html?|astro)$
---

## Web UI rules
- Reuse first. Find the repo's existing components, styles and tokens and extend them; do not invent a new look per page.
- Semantics: `button` for actions, `a` for navigation, real headings in order, one `main`. No clickable `div`.
- Give each input a visible label; icon-only buttons get `aria-label`; images get `alt` (empty if decorative).
- Keyboard: everything usable by Tab/Enter/Space; focus is always visible (never `outline: none` without a replacement); modals trap and restore focus.
- Contrast meets WCAG AA (normal text 4.5, large text 3); color is never the only signal.
- Forms: correct `type`, `name`, `autocomplete`; errors next to the field and say how to fix it; do not block paste; disable submit only while the request runs.
- States: each view needs loading, empty, error and filled states; controls need hover, focus and disabled states. Handle long text and zero/one/many items.
- Layout: works from 320px wide; no fixed widths, no horizontal scroll; set image width and height so the page does not jump.
- Motion: animate only `transform` and `opacity`; honor `prefers-reduced-motion`; never `transition: all`.
- Copy: a button says what it does; an error says what went wrong and what to do next. No lorem ipsum.
- Avoid the generic look: identical icon-heading-text card grids, gradient text, decorative blur, one-sided colored borders, emoji as icons.
- Evidence: you cannot see the screen. Prove it with tests that render the page (the repo's test client, Playwright or snapshots), assert roles and labels, and an HTTP smoke check that the page loads. In your final note say what you could not check visually.
