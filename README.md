# UX4G Clay Kids

A **UX4G theme** and a **child-safe component pack**, built on [UX4G Design System 3.x](https://github.com/ux4g-negd/web_design_system) (the Government of India design system).

- `data-theme="clay"`: a hand-sculpted plasticine look for every stock UX4G component: solid modelling-clay colour, thumbprint grain, rolled-rope edges, squashy shapes, chunky Fredoka type. It matches [clay-design-system](https://github.com/taurian009/clay-design-system). Same shape as the official `neel`, `gul` and `rekh` themes, so it drops in the same way.
- `ux4g-kids-*`: 20+ components for services that children use or that are made for parents of young children: parent gate, DPDP-style consent, hold-to-confirm, bottom nav, toasts, rewards, screen-time controls, 56px touch targets.

> Independent community contribution. Not affiliated with or endorsed by MeitY, NeGD or the UX4G team. Built to be proposed upstream (see [docs/PROPOSAL.md](docs/PROPOSAL.md)).

![Kids screens](docs/screens-mobile.png)

![Stock UX4G on the left, the same markup with data-theme="clay" on the right](docs/compare.png)

## Try it in 30 seconds (no build, no npm)

```bash
git clone https://github.com/taurian009/ux4g-clay-kids.git
cd ux4g-clay-kids
python3 -m http.server 8000      # then open http://localhost:8000/examples/
```

Or open `examples/index.html` straight from disk. The examples load UX4G 3.4.0 from the official CDN, pinned with its published SRI hash.

## Use it in your project

```html
<html lang="en" data-theme="clay">   <!-- the theme must sit on <html>, like every UX4G theme -->
<head>
  <link rel="stylesheet" href="https://cdn.ux4g.gov.in/UX4G@3.4.0/index.css"
        integrity="sha384-hn/iFlVdVAhK0ZgEJL7exzmNxZnnTnPsPxMAel2FfVz9jAHthyCPe8cEdCYa2cIx" crossorigin="anonymous">
  <link rel="stylesheet" href="dist/ux4g-clay-kids.css">   <!-- theme + skin + kids pack, 41 KB -->
</head>
<body>
  <button class="ux4g-btn-primary ux4g-btn-m">Stock UX4G button, now clay</button>
  <button class="ux4g-kids-btn ux4g-kids-btn--lg">Big kids button</button>
  <script src="dist/ux4g-kids.js"></script>                  <!-- optional: gate, toast, hold, stars -->
</body>
```

With npm, React or Angular: `npm install ux4g-web-components`, then import `dist/ux4g-clay-kids.css` after the UX4G stylesheet. See [docs/THEMING.md](docs/THEMING.md).

Want only the colours and font? Load `src/themes/theme-clay.css` alone. Want only the kids pack? Load `src/components/kids/*.css`; it falls back to neutral values in any other UX4G theme.

## What is in the box

| Path | What |
|---|---|
| `src/themes/theme-clay.css` | Theme tokens: palette (clay blue, orange, yellow, warm neutrals), Fredoka plus Noto Sans fallback, radii. Status colours are left as UX4G ships them. |
| `src/themes/clay-skin.css` | Optional finish for stock components (grain, rope borders, clay shadows) and **contrast fixes** for stock alerts and the danger button. |
| `src/components/kids/` | The kids pack, one CSS file per group. |
| `src/ux4g-kids.js` | 5 KB runtime, no dependencies, no inline handlers, no storage, no network. |
| `dist/` | Built bundle (checked in so you can clone and go). `node scripts/build.mjs` rebuilds it. |
| `examples/` | Gallery plus 7 screens: home, story, rewards, parent gate (closed and open), consent, settings. |
| `docs/` | Guidelines, DPDP checklist, accessibility, theming, components, proposal, upstream findings. |
| `test/e2e.py` | 45+ browser checks. `scripts/check-contrast.py` checks the palette. |

## Components

Stock UX4G, re-skinned: button, card, input, alert, switch, checkbox, tab, progress, modal.
Kids pack: button (hold to confirm), card, story tile, sticker, chip, avatar with googly eyes, stars, progress ring, progress bar, bottom nav, header, step dots, pill tabs, toast, tooltip, empty state, loader, parent gate, consent list, field, screen-time stepper, bedtime toggle, leave-app interstitial, read-aloud and text-size controls.

Full usage and markup for each: [docs/COMPONENTS.md](docs/COMPONENTS.md).

## Design rules baked in

1. Touch targets 56px, never below 48px (tested).
2. 18px body text, 1.5 line height. Fredoka for Latin, UX4G's bundled Noto Sans for Indian scripts (Devanagari, Kannada, Tamil, Telugu and more).
3. Every colour pair is contrast-checked (`python3 scripts/check-contrast.py`).
4. Motion is decoration: everything stops under `prefers-reduced-motion`.
5. Grown-up areas sit behind a gate with an adult-level question; destructive actions need a hold.
6. Consent is never pre-ticked, one purpose per row, "No thanks" as strong as "I agree".
7. No tracking by construction: the runtime makes no network calls and stores nothing.

Details and the reasoning: [docs/GUIDELINES.md](docs/GUIDELINES.md), [docs/DPDP.md](docs/DPDP.md), [docs/ACCESSIBILITY.md](docs/ACCESSIBILITY.md).

## Test

```bash
python3 scripts/check-contrast.py                       # palette, WCAG ratios
pip install websocket-client && python3 test/e2e.py     # needs Chrome or Chromium
```

## License

MIT for the code (same as UX4G web). Fredoka is SIL Open Font License 1.1 (`src/fonts/OFL.txt`).

## CI

`docs/ci.yml.example` is a ready GitHub Actions workflow. Copy it to `.github/workflows/ci.yml` (the token used to publish this repo had no `workflow` scope, so it is not installed).

## Pitch material

`pitch/one-pager.pdf` (A4) and `pitch/deck.pdf` (9 slides) are for the proposal route to the UX4G team. HTML sources sit beside them (`one-pager.html`, `deck.html`, `pitch.css`); edit and re-print from Chrome. Contact details in both are placeholders.
