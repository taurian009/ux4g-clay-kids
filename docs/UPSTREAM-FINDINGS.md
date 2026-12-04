# Findings on UX4G Web 3.4.0

Measured on 5 Dec 2026 against `https://cdn.ux4g.gov.in/UX4G@3.4.0/index.css` and the source in `github.com/ux4g-negd/web_design_system` (MIT). Method: render the stock component in headless Chrome, read computed foreground and background colours, apply the WCAG 2.x contrast formula. Script: see `test/e2e.py` section 4b (run it with `?theme=light` in `examples/stock-frame.html`).

## 1. Alert text fails AA in all four statuses

`.ux4g-alert-*` sets `--ux4g-alert-text` to the `-default` status text token (the -600 shade), on the `-soft` background. At 16px regular text AA needs 4.5:1.

| Alert | Text | Background | Ratio |
|---|---|---|---|
| info | rgb(19,194,194) | rgb(201,247,242) | **1.90:1** |
| warning | rgb(250,140,22) | rgb(255,231,191) | **1.98:1** |
| success | rgb(18,137,55) | rgb(221,248,216) | **3.97:1** |
| error | rgb(219,55,45) | rgb(255,236,238) | **4.02:1** |

Source: `src/components/alert.css`, lines 13 to 37 (`--ux4g-alert-text: var(--ux4g-text-info-default)` and its siblings).

**Suggested fix:** use the `--ux4g-text-status-*` tokens, which already exist in `colors-semantic.css` and map to the -800 shades. With that change the ratios are 5.25, 4.51, 8.24 and 8.25 (this is what `clay-skin.css` does).

## 2. Danger button is just under AA

`.ux4g-btn-danger`: text rgb(250,250,250) on rgb(219,55,45) = **4.38:1** at 16px medium weight. **Suggested fix:** `--ux4g-color-red-700` as the base fill.

## 3. Not issues, but worth knowing

- The README input example (`<div class="ux4g-input-container"><label>..</label><input>`) does not match the shipped CSS, which styles a `.ux4g-input` wrapper around `input.ux4g-input-input`. Following the README snippet gives an unstyled input.
- A theme set on a wrapper element does not re-resolve semantic tokens, because those are defined at `:root`. Fine for the official themes (they sit on `<html>`), but worth a line in the docs.

## How to report these

Open one issue per finding at https://github.com/ux4g-negd/web_design_system/issues with the table above and the suggested fix. A PR for finding 1 is a four-line change in `alert.css`. This repo does not file anything on anyone's behalf.
