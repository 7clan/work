# Package catalogue revision — 2 January 2027

Module 19.0.1.5.0. Scope: package section, footer approval notice, related responsive styles and test coverage. All nine client-supplied session/validity pairs are represented in both languages; no prices, payment, booking or form inputs. The social-media graphics are not embedded. The existing gallery, equipment markers, logo animation and page-scoped language switch remain.

## Actual checks
- Upgraded the previously installed native module in Odoo 19.0-20261223 with PostgreSQL 16.16; Odoo test result: 0 failed, 0 errors of 2 tests. Native GET /fff returned HTTP 200.
- Rendered native Odoo and offline reference in Chromium at 320, 390, 768 and 1440px, English and Arabic. Eight comparisons of hero and full-page screenshots: zero different RGB pixels and zero mean absolute error. Checked exact nine plans, category text, no prices, no horizontal clipping, no JS errors, gallery scenes and equipment markers.
- Checked normal-motion intro, skip, replay, Escape, hero drift and catalogue enquiry navigation.
- Static manifest/Python/XML/asset and JavaScript syntax checks passed. The client review export is a static rendering of native page markup; it is not an Odoo deployment.
- Historical video and previous QA evidence are retained as earlier-revision records. No production deployment, payment processing, accounts or real operations have been configured.
