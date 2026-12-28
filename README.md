# Independent Saudi fitness website — Next.js

Real runnable source for an Arabic, mobile-first RTL public portfolio and payment-entry flow. No Odoo, Supabase, Laravel, credentials, external payment SDK, or database is required for this implementation. It does **not** collect or store customer information. The visual direction uses forest tones, lime accent and abstract clearly marked image placeholders instead of fabricated photographs. Brand text, service details and packages are unapproved.

## Run locally

Node.js 22.18+ (tested on Node 24.24.0), npm 10+; dependencies pinned in package-lock. Next.js 16.5.3, React 19.3.1 and TypeScript. Use your own machine, not a deployed server.

```sh
npm ci
npm run dev -- --hostname 127.0.0.1 --port 3000
```

Open http://127.0.0.1:3000/ . For production-build preview only (not public hosting):

```sh
npm test
npm run typecheck
npm run build
npm run start -- --hostname 127.0.0.1 --port 3000
```

- Home: `/` (services, portfolio, trainers, packages, contact).
- Checkout: `/checkout?package=18` then select a method and success, refusal or cancellation. Server validates allowlisted package/provider/result; GET only displays a simulation. Invalid and repeated values are rejected. No real currency amount, external calls, orders or package activation.
- Policies: `/policies` (approval required).
- Native link anchors, keyboard skip link, focus states, reduced motion, RTL at root; no external asset/font dependencies. Mobile navigation uses wrapping links.
- `lib/catalog.ts` and `app/page.tsx` hold the content; edit after client approvals, replace PhotoSlot with licensed local photos and alt text, configure real contact channels. `lib/demo.ts` validates mock selections; the mock must NOT be converted into a real payment callback.

## Structure and boundaries
```
app/                 pages, shared components, styles
lib/                 catalog and pure demo validation
tests/               Node unit tests; optional browser check
next.config.ts       preview headers, noindex
package-lock.json    reproducible dependencies
COMPARISON.md        tradeoffs, hosting, payments, handover
CHECKS.md            actual verification and limitations
```
The frontend renders in the browser; a Next.js Node service serves the pages and server-side checkout preview. No separate backend process or DB today. A private trainer system is intentionally absent; it will be separate until integration is approved. No production auth/RBAC, CMS, booking, health data, online invoice, checkout transaction or real payment endpoint. Do not expose this preview publicly; noindex is not access control. Review the launch gates in COMPARISON.md.

Optional browser checks: install Python Playwright and its Chromium using `python -m pip install playwright` and `python -m playwright install chromium`; while running the site, execute `python tests/browser_check.py --base http://127.0.0.1:3000`. It also supports a supplied Chromium binary via CHROMIUM_BIN.
