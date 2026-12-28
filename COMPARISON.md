# Native Odoo vs independent Next.js

Both branches are working-source previews for the same public website scope. Neither is a production store or an internal management system. The Arabic brand text, identity, gallery/photo placeholders and labeled AI concept images, trainer information, contact details, prices and policies are placeholders. Training categories and 8/18/32 sessions over 1/2/3 months were discussed preliminarily and need confirmation. No package or offer is approved.

| Dimension | Native Odoo (fully-odoo) | Independent (independent-nextjs) |
| --- | --- | --- |
| Frontend | Odoo 19 QWeb templates, scoped CSS; cinematic indigo/orange editorial sports style | Next.js App Router, React, TypeScript, custom CSS; bold athletic style |
| Backend | Odoo HTTP controllers and Odoo runtime | Next.js server rendering and stateless validation |
| Database | Odoo needs PostgreSQL; module defines no business model and stores no checkout/customer data | No DB for this scope; later managed PostgreSQL only when confirmed |
| Deployment | Odoo 19 custom-addon-capable hosting; Docker local reference | One managed Node.js service; local npm |
| Admin | Native Odoo backend exists for platform management, but this module adds no trainer records or staff roles | No public or private admin added; source-controlled content |
| Payment | Mock routes only; evaluate native payment/provider addons when approved | Mock routes only; integrate approved hosted checkout or request links when approved |
| Operations | Separate database/system initially; later verify Odoo apps, modules, roles and licensing | Separate platform initially; integrate later through server API, no duplicate records |
| Cost | Hosting, Odoo edition/licensing/user count and support depend on choice | Node hosting, domain/email, optional DB and maintenance; no Odoo license for public site |
| Fit | Strong candidate if business later wants Odoo and custom addon hosting is suitable | Simpler standalone site and more frontend flexibility; recommended first if phased launch remains the priority |

## Before any live launch (both)
- Approve brand/logo/photos (including permission for images of children), actual trainer profiles, content, service delivery locations, scope and contact details. Confirm package numbers, duration, price, currency, expiry, refund and cancellation rules. Replace placeholders; fill privacy/terms with approved policy. Confirm whether self-service booking is wanted; no booking is implemented.
- Confirm whether public payment is a requested payment link/manual reconciliation or automated checkout; exact gateway identity (the other provider is unconfirmed), card/mada/Apple Pay needs, business eligibility and supported service fulfillment/capture/refund rules. Do not use one-time payment links as reusable public CTAs.
- Tabby/Tamara: client owns business merchant accounts, settlement bank and billing; obtain permitted scoped sandbox access only once authorized. No passwords, OTPs, card data, bank credentials or live keys in code or chats. Implement server-side orders, verified amount/currency/status/order, authenticated webhooks, idempotency, retries, cancellations, refund and settlement reconciliation; never activate a package from browser success. Confirm provider's current Odoo compatibility/edition if relevant. No provider has been contacted or integrated.
- Confirm Saudi physical origin and DB/backup/log location requirements (CDN alone is not enough). Confirm provider capabilities and actual prices/renewals/VAT, admin access from Lebanon, patching, TLS, logs, secure secrets, restore/recovery, monitoring and applicable privacy/transfer obligations. No provider is selected. Candidate for Node: Skyline Cloud Riyadh advertised managed Node/PostgreSQL, subject to proof-of-deployment and sizing; published entry 49 SAR (~USD 13.07)/month before VAT, not final. Google Cloud Dammam/CNTXT is an alternative with account/reseller arrangements; do not assume Odoo cloud has a Saudi physical data center. Render/Supabase hosted regions did not list Saudi in previous research. Domain/email are separate and client-owned. Verify current facts before purchase.
- Future separate operations scope: owner and trainer access, assigned customers, appointments, completed/cancelled sessions and optionally session balances. Confirm access rules, exact fields and data retention, then separately quote and implement; no public routes to records, no actual tracking built. Later, integrate verified paid orders and entitlements server-side when approved, with audit trail/role testing. Odoo hosted external API access may require its Custom subscription; confirm current terms. No invoice or automated reconciliation promised.
- Deploy only after client approval, local and sandbox acceptance, backup/restore, monitoring, access/privacy review, payment approvals, and legal copy. Preview noindex is not access control: never expose preview to Internet without authentication.
- Client controls domain, hosting, billing, merchant account, professional email, MFA and recovery. Developer works remotely with scoped access. No deployment/account creation/purchase was performed.

## Primary technical references
- https://www.odoo.com/documentation/19.0/developer/howtos/website_themes/theming.html
- https://www.odoo.com/documentation/19.0/developer/reference/backend/http.html
- https://www.odoo.com/pricing
- https://www.odoo.com/cloud-sla
- https://nextjs.org/docs/app/getting-started/deploying
- https://docs.tabby.ai/
- https://docs.tamara.co/docs/direct-quick-start-guide
- https://docs.tamara.co/docs/odoo-19
- https://cloud.alskyline.com/nodejs-hosting-saudi-arabia
- https://docs.cloud.google.com/docs/dammam-region-access
- https://supabase.com/docs/guides/platform/regions
- https://render.com/docs/regions
