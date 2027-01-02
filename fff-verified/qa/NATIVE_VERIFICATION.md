# FFF native Odoo 19 verification — 2 January 2027

**PASS** for the public informational module and tested visual parity.

## Environment and exact reference
- Odoo 19.0-20261223 (official image, Community runtime), PostgreSQL 16.16, Chromium 143.0.7499.0. Both server processes bound to loopback in a disposable environment.
- Reference: `FFF_Studio_Enhanced.html` used for the client videos, SHA-256 `ca30dbd46296e9127de5533c7fe6105760ac6c336fce296e89f02ac1e03f1c30`.
- Original archive's preview file was byte-for-byte the same reference. Original actual Odoo module installation succeeded.

## Issue located and fixed
Odoo's standard auto-hide-menu script identifies `header#top` as its native navigation, then expects a `.top_menu` child. The FFF custom header has its own navigation. This triggered a null `querySelector` exception. The solution changes only the internal anchor ID and its three links from `top` to `fff-top`; no design, CSS, fonts, photos, content or motion code changed. Manifest bumped to 19.0.1.4.1. The updated module was installed as an upgrade on the test database. The offline preview in this package was regenerated from the updated QWeb markup.

## Checks actually executed after the fix
- Odoo native HttpCase: 1 test, zero failures/errors, `/fff` status 200, noindex header and no payment checkout path.
- Browser width 320, 390, 768 and 1440 px, English LTR / Arabic RTL; screenshot hero and complete page in both languages, 16 total paired comparisons with original reference. RGB pixel differences: **0** for every pair, identical image dimensions. Reduced-motion mode used for reproducible static comparisons.
- Language switch, image loading, no horizontal overflow, three gallery scenes and all four equipment marker controls checked at all widths; no page JavaScript errors.
- Native normal-motion mobile check: intro, skip, replay, Escape dismissal and hero drift passed, no JavaScript errors.
- Static source validation of corrected manifest, XML, Python, assets and anchor targets.

The machine-readable outputs are `native-browser-results.json` and `native-rgb-parity.json`. All tests were performed locally: no paid hosting, public deployment, external merchant calls, real payments, data collection, or GitHub write.

## Scope
This validates the visual public website as tested, not an end-to-end payment or booking system. The final URL/domain, real Odoo permissions, active theme and production environment should be retested before launch, especially after theme/module updates. No native drag-and-drop website-builder support, authenticated operations dashboard, real payments, client contact forms, appointment tracking or commission logic is included. Browser coverage was Chromium; Safari/Firefox and actual physical devices still require launch checks. Odoo's default website still has its own homepage; the FFF page is `/fff` until the client approves homepage setup.
