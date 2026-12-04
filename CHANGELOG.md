# Changelog

## 0.2.0 (2026-12-05)
- Look rebuilt to match clay-design-system. Solid saturated clay fills with a thumbprint grain, rope outlines on cards and dialogs, squashed-ball buttons, groove inputs and switches, coloured slab alerts and toasts, a sandy slab page background, white-clay chips and pills with a raised red active state, googly-eye avatars and loader.
- Same tokens as clay-design-system (rope 6px, lift, dent, sheen, radii). Two deliberate differences: sand and orange are a little lighter so ink text passes 4.5:1 on the grainy fills.
- Contrast check now includes the grain: fills are tested at 78% brightness (measured on the real texture). 28 checks, all pass.
- Fixed the checkbox in the stock demo frame (wrong class), custom clay checkboxes in the consent list, rewards card moved to blue so yellow stars show.
- New: examples/compare.html, scripts/shots.py (regenerates all screenshots and the pitch PDFs).
- Pitch one-pager and deck restyled in clay; PDFs are page images (about 0.9 MB and 2.7 MB).

## 0.1.0 (2026-12-05)
- Theme `clay` for UX4G 3.4.x: palette, font stack with Noto Sans fallback for Indian scripts, radii. 19 contrast checks.
- Clay skin for stock buttons, cards, inputs, alerts, switches, progress. Fixes alert text contrast in all four statuses and the danger button.
- Kids pack: button, hold to confirm, card, story tile, chip, sticker, avatar, stars, ring, bar, bottom nav, header, dots, pill tabs, toast, tooltip, empty state, loader, parent gate, consent list, field, screen-time stepper, bedtime toggle, leave-app interstitial, reading helper.
- Runtime `ux4g-kids.js` (gate, toast, hold, stars, read aloud). No network, no storage.
- Examples: gallery, 7 screens. Docs: guidelines, DPDP checklist, accessibility, theming, components, proposal, upstream findings.
- Tests: palette contrast, 50+ browser checks.
