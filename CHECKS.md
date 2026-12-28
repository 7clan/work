# Verification — native Odoo website

Executed in local Linux workspace with Python 3.12 and Chromium via Playwright. No Odoo, PostgreSQL server or Docker executable was available here. The addon is authored for Odoo 19.0's documented custom module/controller/QWeb/asset interfaces; **installation and native rendering have not yet been verified in a running Odoo instance**.

| Actual check | Result |
|---|---|
| python tools/check_module.py | PASS — 4 unit/static checks covering manifest/data/asset existence (including fonts and WebP), XML parse, Python AST parse, complete section/navigation, 27 valid checkout combinations, invalid/repeated values and no injected script |
| Loopback layout adapter (tools/preview.py) | PASS |
| Playwright against layout adapter at 320, 390, 768 and 1440 px | PASS — RTL, required sections, no horizontal overflow, package preselection, Tamara and all three outcomes, repeated package rejection, policies, no page errors or external requests |
| Screenshot review of adapter | PASS for inspected layouts; reworked mobile photographic hero, improved service image crop, reviewed desktop and mobile |
| Native Odoo HttpCase and install/update in Odoo 19 | NOT RUN — Odoo/DB/Docker unavailable; included runnable tests and instructions |

The adapter implements only the restricted template subset used by this addon, not QWeb itself; it uses the same XML, catalog, CSS and simulated logic. It does not prove Odoo install compatibility, actual native frontend asset compilation, website-layout interaction or editing. Validate installation and native browser behavior in a fresh Odoo 19 database (Community/Enterprise) before presenting it as production-ready. Verify standard Odoo admin permissions separately and do not expose a demo DB outside loopback. No actual customer order, booking, payment transaction, private tracker or sensitive data. Locally generated conceptual artwork is explicitly labeled as illustrative and is not a photograph of the client, location or trainers. Trainer portraits remain placeholders. Locally hosted Noto fonts and optimized WebP images load without third-party requests; native website-builder drag/drop editing is not implemented. The redesign updates presentation only; checkout controls, server-side demo validation, public/private separation and production blockers remain unchanged.
