# Components

All markup works without JavaScript unless marked **JS**. Sizes in this page: target 56px.

## Button
```html
<button class="ux4g-kids-btn">Primary</button>
<button class="ux4g-kids-btn ux4g-kids-btn--secondary">Secondary</button>
<button class="ux4g-kids-btn ux4g-kids-btn--sun">Sun</button>
<button class="ux4g-kids-btn ux4g-kids-btn--ghost">Ghost</button>
<button class="ux4g-kids-btn ux4g-kids-btn--lg ux4g-kids-btn--block">Large, full width</button>
<button class="ux4g-kids-btn ux4g-kids-btn--icon" aria-label="Favourite"><span class="ux4g-icon-outlined" aria-hidden="true">favorite</span></button>
```
Disabled uses the `disabled` attribute and shows a dashed outline.

## Hold to confirm (JS)
```html
<button class="ux4g-kids-btn ux4g-kids-btn--secondary" data-kids-hold="1200">Hold to delete</button>
<script>document.addEventListener("kids:hold", e => { /* confirmed */ });</script>
```
Pointer: hold. Keyboard: hold Space or Enter. Release early cancels.

## Card, story tile, chip, sticker
```html
<a class="ux4g-kids-card ux4g-kids-story" href="story.html">
  <span class="ux4g-kids-story__art" aria-hidden="true"><span class="ux4g-icon-outlined">pets</span></span>
  <span><span class="ux4g-kids-story__title">Title</span>
    <span class="ux4g-kids-story__meta"><span class="ux4g-kids-chip ux4g-kids-chip--age">Ages 3 to 6</span></span></span>
</a>
```
Variants: `ux4g-kids-card--blue|orange|sun`, `ux4g-kids-story--locked`. Sticker: `.ux4g-kids-sticker`, add `data-locked` for not yet earned.

## Avatar with googly eyes (JS optional)
```html
<span class="ux4g-kids-avatar ux4g-kids-avatar--blue" aria-hidden="true"><span class="ux4g-kids-eye"></span><span class="ux4g-kids-eye"></span></span>
```
Colours: default orange, `--blue`, `--sun`, `--green`; size `--lg`. Eyes follow the pointer when `ux4g-kids.js` is loaded and motion is allowed.

## Stars, ring, bar
```html
<div class="ux4g-kids-stars" id="s" role="img" aria-label="3 of 5 stars">
  <span class="ux4g-kids-star" data-on></span> ... </div>
<script>ux4gKids.stars(document.getElementById("s"), 4, 5);</script>  <!-- updates label, pops newest -->

<div class="ux4g-kids-ring" style="--value:60" role="progressbar" aria-valuenow="60" aria-valuemin="0" aria-valuemax="100" aria-label="Week"><span>60%</span></div>
<div class="ux4g-kids-bar" style="--value:70" role="progressbar" aria-valuenow="70" aria-valuemin="0" aria-valuemax="100" aria-label="Progress"><span></span></div>
```
Sizes: `ux4g-kids-stars--sm|--lg`. Ring colours: `--sun`, `--orange`.

## Bottom nav
```html
<nav class="ux4g-kids-nav" aria-label="Main">
  <a class="ux4g-kids-nav__item" href="home.html" aria-current="page"><span class="ux4g-icon-outlined" aria-hidden="true">home</span>Home</a>
  <button class="ux4g-kids-nav__item ux4g-kids-nav__item--grownup" data-kids-gate="settings.html"><span class="ux4g-icon-outlined" aria-hidden="true">lock</span>Parents</button>
</nav>
```
Fixed to the bottom, safe-area aware, arrow keys move focus (JS). Put it inside `.ux4g-kids-screen` (adds bottom padding).

## Header, step dots, pill tabs
`ux4g-kids-header`, `ol.ux4g-kids-dots > li[aria-current="step"]`, `.ux4g-kids-pills > .ux4g-kids-pill[aria-selected]`.

## Toast (JS)
```js
ux4gKids.toast("Story saved");
ux4gKids.toast("No internet", { kind: "oops", icon: "wifi_off", ms: 6000 });   // kind: info | oops
```
Text only (never HTML), polite live region, 56px close target. Declarative: `<button data-kids-toast="Saved">`.

## Tooltip
```html
<span class="ux4g-kids-tip"><button aria-describedby="t">Need help?</button><span class="ux4g-kids-tip__bubble" role="tooltip" id="t">Tap the speaker.</span></span>
```
Shows on hover and focus.

## Empty state, loader
`.ux4g-kids-empty` (avatar, heading, one sentence, one button). `.ux4g-kids-loader` with two `<span>` eyes; give it `aria-label="Loading"`.

## Parent gate (JS)
```js
ux4gKids.gate({ onPass() { location.href = "settings.html"; }, onCancel() {} });
```
or `<button data-kids-gate="settings.html">`. Multiplication question, 3 misses lock for 30s, Escape and Go back close it, focus is trapped, background is `inert`, focus returns to the opener.

## Consent
```html
<ul class="ux4g-kids-consent__list">
  <li class="ux4g-kids-consent__row"><input type="checkbox" id="c"><label for="c"><strong>Save progress</strong><span class="ux4g-kids-field__hint">Delete any time.</span></label></li>
</ul>
<div class="ux4g-kids-consent__never"><span class="ux4g-icon-outlined">verified_user</span><span><strong>We never</strong> track your child or show ads.</span></div>
```
Nothing pre-ticked. Required items: `checked disabled`.

## Field, screen time, bedtime toggle
`.ux4g-kids-field` (label, input or select, hint), `.ux4g-kids-timebox` (minus, output, plus), `label.ux4g-kids-toggle` with a real checkbox `role="switch"` inside.

## Leave-app interstitial
`.ux4g-kids-leave` with the URL in `.ux4g-kids-leave__url` and a hold button.

## Reading helper (JS)
`data-kids-read="#id"` reads that element aloud with the device voice. `data-kids-text="normal|large|xlarge"` sets `data-text` on the screen.

## Layout helpers
`.ux4g-kids-screen` (480px column, safe areas, 18px text), `-stack`, `-row`, `-grid-2`, `-sr-only`.
