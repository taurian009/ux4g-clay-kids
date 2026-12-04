# Proposal: a clay theme and a child-safe pack for UX4G

## The gap

UX4G 3.x covers 60+ components for citizen services and ships three brand themes (neel, gul, rekh). It has nothing for services where the user is a child, or where a parent decides on a child's behalf: Poshan and anganwadi tools, school and scholarship apps, DIKSHA-style learning, health and immunisation reminders, Bal Aadhaar enrolment. Those services now fall under Section 9 of the DPDP Act (verifiable parental consent, no tracking of children).

## What this repo adds

1. **A fourth theme, `clay`**, same shape as the existing three, with contrast checked and Indian scripts in the font fallback. No component changes.
2. **A kids pack** with the parts that do not exist yet: parent gate, consent list, hold to confirm, bottom nav, toast, stars and rings, screen-time controls, leave-app interstitial.
3. **Guidelines and a DPDP checklist** written as UI decisions.
4. **Tests**: palette contrast, computed contrast on stock components, touch targets, accessible names, no horizontal scroll at 320px, gate and hold behaviour.
5. **Findings** on stock 3.4.0 (alert contrast in all four statuses, danger button), with a four-line fix.

## Fit with the UX4G repo

Files sit at the same paths as upstream (`src/themes/theme-*.css`, `src/components/*.css`), use the `ux4g-` prefix, and need no build tool. The kids components are CSS-first, with a 5 KB optional runtime that needs no network and stores nothing.

## Suggested path

1. Land the contrast fixes (small PR to `alert.css` and `button.css`).
2. Add `theme-clay.css` beside `theme-neel/gul/rekh`.
3. Review the kids pack as `src/components/kids/` or as a separate package `ux4g-kids`.
4. Pilot on one real child-facing service and test with parents.

## Risks and open questions

- Fredoka is for Latin text only. Regional-language typography for children needs a design review with native readers.
- The parent gate is a speed bump, not verification. Real consent needs a backend (OTP, government token).
- Screen reader and forced-colours behaviour have not been tested by hand yet (see ACCESSIBILITY.md).
- Whether UX4G wants a child-safe pack in core or as a companion is the maintainers' call.
