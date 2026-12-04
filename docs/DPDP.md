# DPDP Act checklist for children's services

This checklist turns the child-data rules in India's Digital Personal Data Protection Act, 2023 into UI decisions. **It is design guidance, not legal advice.** The service owner (the Data Fiduciary) must confirm obligations and dates with counsel against the official text.

## What the law says (Section 9)

Under Section 9 of the DPDP Act, 2023, a Data Fiduciary must:

1. get verifiable consent of the parent or lawful guardian before processing a child's personal data (a child is under 18);
2. not process data in a way that is likely to cause a detrimental effect on the child's well-being;
3. not track or behaviourally monitor children, or run targeted advertising directed at children.

Sources:
- Act text (MeitY): https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf
- Section 9 text: https://indiankanoon.org/doc/98869575/
- DPDP Rules, 2025 notified 13 Nov 2025 (PIB): https://www.pib.gov.in/PressReleasePage.aspx?PRID=2190014&lang=1&reg=3
- Phased commencement: the child-data obligations are listed as starting 13 May 2027 on https://dpdpr.in/act/section-9/ . Verify the date in the Gazette notification before you rely on it: https://egazette.gov.in/WriteReadData/2025/267647.pdf

## From law to screens

| Requirement | UI answer | Component |
|---|---|---|
| Verifiable parental consent before any processing | Consent screen shown before the child can use the app. The parent proves they are an adult (OTP, or a government-issued token where the service supports one). | `examples/screens/consent.html`, `ux4g-kids-consent__*`, `ux4g-kids-field` |
| Consent must be specific | One purpose per row, plain words, nothing pre-ticked. Required items shown as required. | `ux4g-kids-consent__row` |
| Easy to withdraw | A "Review or withdraw consent" path from Settings, mentioned on the consent screen. | `settings.html` |
| No tracking or behavioural monitoring | The runtime makes no network calls and stores nothing. Do not add analytics SDKs to the child zone. | `ux4g-kids.js` |
| No targeted advertising | No ad slots in the pack. External links only via the leave interstitial. | `ux4g-kids-leave` |
| Minimal data | Nickname, age band, no photo upload, no free-text chat. | guideline 4 |
| Erasure | Hold-to-delete in the grown-up zone. | `settings.html` |

## What the pack does not do

It does not verify a parent. Verifiable consent needs a backend (OTP, DigiLocker-style token, or another method your legal team accepts). The pack gives you the screens and keeps the child zone free of tracking; it cannot make a service compliant on its own.
