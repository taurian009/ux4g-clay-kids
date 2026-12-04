# Accessibility

Target: WCAG 2.2 AA for the clay theme and the kids pack. Services that must meet GIGW or other government rules still need their own audit.

## What is checked automatically

| Check | Where | Result |
|---|---|---|
| 28 colour pairs: palette text and fills, focus ring, and ink or white text on the grainy clay fills (checked at the darkest part of the texture) | `python3 scripts/check-contrast.py` | all pass |
| Stock alerts and buttons under `data-theme="clay"` meet 4.5:1 | `test/e2e.py` | pass |
| No horizontal scroll at 320px on all 7 screens | `test/e2e.py` | pass |
| Every control at least 48px | `test/e2e.py` | pass |
| Every control has an accessible name | `test/e2e.py` | pass |
| `lang` and `title` on every page | `test/e2e.py` | pass |
| Gate: modal, inert background, focus trap, Escape, lockout | `test/e2e.py` | pass |
| Toast text is never parsed as HTML | `test/e2e.py` | pass |
| Reduced motion turns off transitions | `test/e2e.py` | pass |

## Not covered by automation: test these by hand

- Screen reader pass (TalkBack on Android, VoiceOver on iOS) on the gate, consent and stars.
- Zoom to 200% and text-only zoom to 200%.
- Windows High Contrast / `forced-colors`: styles exist (`00-base.css`) but are not visually verified.
- A real child and a real parent.

## Focus

Every `ux4g-kids-*` element gets a 4px dashed ink outline on `:focus-visible` (the clay-design-system focus style). Ink gives well over 3:1 against every clay fill and the sand slab.

## Colour is never alone

Stars have an `aria-label` ("3 of 5 stars"), locked items are dashed and show a lock, errors have text, current nav item has `aria-current`.
