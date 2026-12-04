# Child-safe design guidelines

These are the rules behind the kids pack. Each one says what to do, why, and which component or test enforces it. They are design guidance, not legal advice.

## 1. Who is the user?

Two people use a children's service: the child (reads little or nothing, taps a lot) and the parent or guardian (decides, consents, pays attention to privacy). Design two zones.

| | Child zone | Grown-up zone |
|---|---|---|
| Content | Stories, lessons, stars | Settings, consent, data, links out |
| Reading | Short, big, read-aloud | Normal UX4G density is fine |
| Entry | Open | Behind `ux4gKids.gate()` |
| Look | `ux4g-kids-*` clay | Stock UX4G in clay theme |

Mark the boundary visibly: the "Parents" tab has a lock icon and a different colour (`ux4g-kids-nav__item--grownup`).

## 2. Touch and reading

- Targets are 56px, minimum 48px, 8px or more apart. WCAG 2.2 AA asks for 24px; small hands and early motor control need more. The e2e test fails any control under 48px on every example screen.
- Body text 18px or larger, line height 1.5. Offer three text sizes (`data-kids-text`).
- One idea per screen. One primary action per screen. Icons always come with a label.
- Read aloud (`data-kids-read`) uses the device's own speech engine. Nothing is sent anywhere.
- Language: stack Fredoka first, then UX4G's Noto Sans, which covers Indian scripts. Test every screen in at least Hindi and one regional language. `examples/screens/settings.html` has Kannada text as a rendering check.

## 3. Safety

- **Parent gate.** An adult-level question (a multiplication a child under about 9 cannot do), 3 misses lock it for 30 seconds, Escape and "Go back" always work, focus is trapped and the page behind is `inert`. A gate is a speed bump, not security. Never use it to protect payment or personal data on its own.
- **Hold to confirm.** For leaving the app, deleting data or anything a child could trigger by accident. Keyboard: hold Space or Enter. Pair it with a visible instruction.
- **Leaving the app.** Any external link goes through the leave interstitial and a hold. No ads, no outbound links in the child zone.
- **No dark patterns.** No countdown timers pushing a purchase, no guilt copy ("Your friend is sad"), no streak loss shaming. Rewards celebrate; they never punish. Streaks reset quietly.
- **Time.** Screen-time and bedtime controls (`ux4g-kids-timebox`, `ux4g-kids-toggle`) live in the grown-up zone and are stored on the parent's side.

## 4. Consent and data (see DPDP.md)

- One purpose per row, nothing pre-ticked, required items shown as required and disabled-checked.
- Say what you never do, in the first screen, in plain words (`ux4g-kids-consent__never`).
- Withdrawing consent must be as easy as giving it: one tap path from Settings, shown on the consent screen.
- Collect the least: a nickname beats a full name; an age band beats a birth date.

## 5. Motion

Decoration only. The pack stops all animation under `prefers-reduced-motion: reduce` and the googly eyes stop following the pointer. Never use motion as the only signal.

## 6. Colour

- Status colours (success, error, warning, info) keep their UX4G meaning. The clay theme does not recolour them.
- Never use colour alone: stars carry an `aria-label`, locked items have a dashed outline plus a lock, errors have text.
- Palette contrast is enforced by `scripts/check-contrast.py` (19 checks).

## 7. Writing for children

- Second person, present tense, no negatives where avoidable: "Ask a grown-up" beats "You cannot do this".
- Errors are never the child's fault: "Oops, no internet. Try again?" (`ux4g-kids-toast--oops`).
- Reading level: about Class 1 to 2 for the child zone. Check with a real child.
