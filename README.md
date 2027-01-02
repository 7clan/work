# Feminine Force Fitness — native Odoo 19

**Current verified implementation:** [`fff-verified/`](fff-verified/README.md), module `fff_fitness_website` version 19.0.1.4.1. Start here, not the earlier prototype at the repository root.

- [Actual Odoo desktop/mobile recording](fff-verified/qa/FFF_Native_Odoo19_Proof.mp4)
- [Native verification results](fff-verified/qa/NATIVE_VERIFICATION.md)
- [Current setup instructions](fff-verified/README.md)

Verified against the HTML client video: 16 exact RGB screenshot pairs, native HttpCase passed, and no browser JS errors. Local test only; no live payments or deployment. Original branch prototype is retained below for reference and to avoid deleting prior work.

---

## Earlier prototype (historical)

# Native Saudi fitness website — Odoo 19

Installable Odoo website addon `saudi_fitness_website`, intended for **Odoo 19.0 Community or Enterprise** on a deployment that allows custom Python addons (not standard Odoo Online). Depends only on official `website` (and its transitive dependencies). Uses the native Odoo website layout, QWeb, server HTTP controllers and frontend asset bundle. No headless frontend, Next.js, third-party payment addon or business models. Editorial sports campaign design: midnight indigo, warm orange accent, Kufi Arabic headings, authentic-looking AI-generated conceptual campaign photographs (not actual client facilities or staff), asymmetric services and an editorial package list. All actual business photos, names, prices and identity remain unapproved.

## Option A — full Odoo local installation (requires Docker + Docker Compose)
The compose file uses official Odoo 19.0 and PostgreSQL 16 images. It binds the Odoo HTTP interface to localhost and persists a disposable local DB. Never expose it or reuse production secrets. Use a new local-only database password; e.g. in a POSIX shell:

```sh
export DEMO_DB_PASSWORD="$(python -c 'import secrets; print(secrets.token_urlsafe(24))')"
docker compose up -d
```

Open http://127.0.0.1:8069/ and create a **disposable local development database**, using a local-only admin and generated master password if prompted. If no GUI is desired, a new disposable database can be initialized through Odoo CLI (no credentials embedded here):
```sh
docker compose stop odoo
docker compose run --rm odoo odoo -d fitness_preview -i saudi_fitness_website --without-demo=all --stop-after-init
docker compose up -d
```

For the GUI route, activate developer mode; Apps → Update Apps List; remove the Apps filter, search **Saudi Fitness Website Preview**, and install the addon (website dependency installs automatically). The module intentionally **does not overwrite /** or the existing website's menus/theme globally. Navigate to http://127.0.0.1:8069/fitness (website main page). Add it to a website menu or designate the homepage only after approval. For multilingual DBs the page content itself remains explicitly Arabic RTL; optional Arabic locale can be installed separately.

- `/fitness`: services, profile/gallery, trainers, packages and contact.
- `/fitness/checkout?package=18`: choose a payment provider label and simulate success/decline/cancel. Validation is stateless and uses only allowlisted values.
- `/fitness/policies`: legal-copy placeholders. No real payment, contact submission, customer records or sale orders.
- For module updates: stop Odoo, run `docker compose run --rm odoo odoo -d fitness_preview -u saudi_fitness_website --stop-after-init` (substitute your local DB name), then start again. Keep demo DB isolated. `docker compose down` stops local containers without deleting volumes. Deleting volumes destroys the disposable DB; do that only if intentionally resetting it.

Existing Odoo 19: copy the folder `saudi_fitness_website` into your extra-addons path, restart, update apps list, install using UI or `odoo-bin -d YOUR_LOCAL_DB -i saudi_fitness_website --stop-after-init`. Use the server command/config of your installation. Odoo 18/other versions are not claimed compatible.

## Option B — quick layout preview, no Odoo installation needed
Python 3.10+ standard library only:
```sh
python tools/check_module.py
python tools/preview.py
```
Open http://127.0.0.1:8070/fitness. This is a **layout-only preview adapter** for the module's own XML/CSS/catalog (including checkout state). It does NOT run Odoo, include its native layout/JS, test installation, use a database, or support website editing. It binds loopback and is not production software.

## Verification
See CHECKS.md for tests actually executed. Native Odoo HttpCase tests are included in the addon:
```sh
docker compose stop odoo
docker compose run --rm odoo odoo -d fitness_preview -u saudi_fitness_website --test-enable --test-tags /saudi_fitness_website --stop-after-init
docker compose up -d
```
Substitute database name. These tests require actual Odoo runtime and must pass before any live rollout.

Optional browser check: install Python Playwright and its Chromium (`python -m pip install playwright`; `python -m playwright install chromium`), start option B, run `python tools/browser_check.py --base http://127.0.0.1:8070 --prefix /fitness`. For actual Odoo, point to the Odoo port; native Odoo might make its own background requests; validate separately.

## Boundaries and next steps
Content is in `views/templates.xml`, `catalog.py`, and scoped CSS. Local WebP campaign and service artwork is under `static/src/img/`; replace with authorized client photos before publication. Fonts are the bundled SIL OFL Noto Kufi Arabic Bold and Noto Sans Arabic Regular; their licensing notice is included under `static/src/fonts/LICENSE-Noto.txt`. No remote asset loading or tracking. The module does not alter core data, use sudo, create customer/trainer records, implement website-builder snippets, or implement merchant integration. It does not promise no-code editing of the custom templates. Odoo's standard platform/admin is separate; no custom staff workflow or public access to records is implemented. Keep internal operations on a separate database/system until requirements and roles are confirmed. Public routes return noindex/no-store, but do not rely on that for privacy or access control. Only install on isolated local test DB, verify real Odoo 19 rendering and tests, replace unapproved content, finalize requirements, hosting and approved checkout before production. See COMPARISON.md.
