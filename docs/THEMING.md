# Theming UX4G with clay

## How UX4G themes work

UX4G ships its design tokens as CSS custom properties in cascade layers. Primitive tokens (`--ux4g-color-primary-600`) feed semantic tokens (`--ux4g-bg-primary-strong`), which feed components. The official `neel`, `gul` and `rekh` themes override the primitives on `[data-theme="..."]`. `theme-clay.css` does the same, so components need no changes.

**Set `data-theme="clay"` on `<html>`.** Semantic tokens are resolved at `:root`, so a theme set on a wrapper `<div>` changes the font and neutrals but not the semantic colours. The comparison page uses two iframes for this reason.

## What `theme-clay.css` changes

- Font: `Fredoka`, then `Noto Sans` (UX4G's bundled font, which has the Indian scripts).
- Button radius: a hand-rolled shape.
- Palettes: primary (clay blue), secondary (clay orange), tertiary (clay yellow), neutral (warm sand and ink).
- Not changed: success, error, warning, info.

## What `clay-skin.css` adds (optional)

Solid clay fills with grain texture, rope borders, clay shadows, a dent on press, kids-friendly input size. Every colour is a `--clay-*` token (yellow, orange, red, green, blue, white, sand, ink, each with a deep edge colour) copied from clay-design-system. It is unlayered so it beats UX4G's layers without `!important`. It also fixes the contrast problems listed in [UPSTREAM-FINDINGS.md](UPSTREAM-FINDINGS.md).

## Isolated mode

If you use UX4G beside Bootstrap or Tailwind (`data-ux4g-isolated` on `<html>`), keep `data-theme="clay"` on `<html>` too and load this file after UX4G.

## React and Angular

Import the UX4G stylesheet first, then `ux4g-clay-kids.css`. Add `data-theme="clay"` to the root `index.html`. The runtime `ux4g-kids.js` is optional; the CSS works without it, but `[data-kids-gate]`, `[data-kids-hold]`, `[data-kids-toast]` and `ux4gKids.*` need it.

## Make your own theme

Copy `src/themes/theme-clay.css`, rename the attribute, change the palette. Run `scripts/check-contrast.py` against it (edit the path at the top).
