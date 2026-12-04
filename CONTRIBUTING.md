# Contributing

Thanks for helping. Keep it small, tested and child-safe.

## Setup
No dependencies to run the examples. To rebuild and test:
```bash
node scripts/build.mjs                       # writes dist/
python3 scripts/check-contrast.py
pip install websocket-client && python3 test/e2e.py     # Chrome or Chromium on PATH
```

## Rules
1. **Prefix.** `ux4g-kids-` for components, BEM-ish `__element` and `--modifier`.
2. **Tokens first.** Use `--ux4g-*` tokens with a neutral fallback so a component works in any UX4G theme. No hard-coded brand colours.
3. **Targets.** 48px minimum, 56px default.
4. **Contrast.** Add every new colour pair to `scripts/check-contrast.py`.
5. **Motion.** Anything that moves must stop under `prefers-reduced-motion`.
6. **No tracking.** No network calls, storage, analytics or third-party fonts in the runtime or the examples.
7. **Text, not HTML.** Never put caller strings in `innerHTML`.
8. **Names.** Every control needs an accessible name. Icons are `aria-hidden` and paired with a label.
9. **Tests.** New screen: add it to the list in `test/e2e.py`. New behaviour: add a check.
10. **Rebuild `dist/`** and commit it with your change.

## Commits
Small and described: `feat(kids): hold-to-confirm`, `fix(theme): warning alert contrast`, `docs: DPDP table`.

## Pull requests
Say what changed, show before and after screenshots at 390px width, list which docs you updated, and paste the e2e result.

## Upstream
If a change belongs in UX4G itself (for example the alert contrast fix), open it there too: https://github.com/ux4g-negd/web_design_system
