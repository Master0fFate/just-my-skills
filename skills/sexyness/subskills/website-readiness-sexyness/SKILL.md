---
name: website-readiness-sexyness
description: >-
  Check or implement public-website launch readiness and narrow website readiness
  checks: error routes, metadata, discoverability, responsive journeys, forms,
  privacy, consent, analytics, and contact details. Not a broad repository audit,
  visual redesign, structural refactor, or legal certification.
disable-model-invocation: true
---

# Website Readiness Sexyness

Use for shipping a public website or a scoped readiness check. Follow the
[parent working contract](../../SKILL.md): reviews and audits are read-only unless
fixes are requested. This is not a broad repository-readiness audit, a visual
redesign, or legal advice. Use sibling playbooks for distinct, necessary code,
architecture, smoothness, accessibility, or performance work.

## Scope and workflow

1. Identify the actual routes, deployment environment, hosting boundary, public
   and private content, canonical and indexability rules, and the critical user
   journey. Establish which business, data, consent, and legal questions apply.
2. Inspect the implementation, manifest and lockfile for framework versions,
   and hosting configuration. Consult current applicable framework and hosting
   documentation before implementing. Centralize shared metadata and configuration
   where appropriate while preserving route-specific values.
3. For each relevant item below, record **pass**, **fail**, **not applicable**,
   or **blocked**, with observable evidence or a reason. An unknown is not a
   pass; an item outside the agreed scope is not silently assessed.
4. Make only authorized, small changes. Applying this playbook does not authorize
   installing analytics, publishing legal text, submitting real forms or messages,
   placing or charging orders, changing production configuration, or sending data
   externally. Use a public or sandboxed critical journey where authorized.

## Readiness checks

1. **Custom 404 page.** Unknown direct URLs and refreshes return a real HTTP 404
   at the hosting boundary and show useful navigation or recovery. A homepage
   redirect or HTTP 200 is a soft 404. SPA noindex mitigation alone does not pass
   the HTTP status check; report a hosting blocker if the status cannot be fixed.
2. **CTA above the fold.** Where a conversion or task CTA fits the page, give it
   a clear, real next action visible in representative initial mobile and desktop
   viewports. Do not force a duplicate sales CTA on reading, private, or task
   screens, or claim visibility at every viewport.
3. **Meta title per page.** Public routes have meaningful route-specific `<title>`
   values, with a brand suffix where appropriate. Inspect the direct-load
   published or preview response, not just client navigation.
4. **Meta description per page.** Each public route has a truthful, distinct,
   useful description. A shared default is a fallback, not the description for
   every page. Do not invent claims or promise rankings.
5. **Open Graph image.** Supply a useful page image or approved branded fallback,
   plus `og:title`, `og:type`, `og:url`, `og:image`, and `og:image:alt`. Use
   absolute public URLs without localhost or preview leaks. Inspect crawler-readable
   HTML, fetch the image, check its content type and representative crop; hydrated
   DOM alone is insufficient. Do not submit URLs to third-party preview services
   automatically.
6. **Favicon set.** Use existing approved assets for declared icons and actual
   platform needs. Fetch every declared URL and check visibility on light and dark
   backgrounds. Do not require a full PWA icon set for a non-PWA site.
7. **robots.txt.** Check the correct origin and environment: staging restrictions
   must not accidentally ship to public production, and private routes must not be
   exposed as a side effect. Robots is crawl guidance, not access control or
   reliable noindex. Protect confidential and staging content with authentication;
   where noindex is used, ensure crawlers can access the directive.
8. **sitemap.xml.** Generate from actual public, canonical, indexable routes with
   absolute deployed-origin URLs. Exclude private, noindex, error, redirect,
   duplicate, and tracking URLs. Fetch and parse it and check representative URL
   statuses. Inclusion does not guarantee indexing.
9. **Alt text on every image.** Give informative images purpose-driven alt text,
   decorative or redundant images `alt=""`, and functional images a name describing
   the action or destination. Do not turn filenames into noisy descriptions or
   overdescribe decoration. Make information in informative backgrounds accessible.
10. **Mobile breakpoints.** Verify content-led reflow without clipping or
    unintended overflow at narrow, wide, and intermediate widths, using real long
    content. Exercise touch, keyboard, and zoom; preserve input labels and focus.
    A screenshot alone is not evidence of usable interaction.
11. **Sticky mobile CTA.** Use only when it helps the workflow, not as a default
    sales strip. Check safe areas, virtual keyboard, focused inputs, footer, banners,
    and short viewports: content must remain usable without obstruction or competing
    primary actions. Mark not applicable with a reason when it is not useful.
12. **Loading states.** Initial and async requests expose appropriate pending,
    success, empty, and error states, prevent accidental repeats, keep layout stable,
    and provide appropriate live feedback. Exercise latency, failure, and retry.
13. **Form error states.** Check client and server validation, field-associated
    messages, and summary or focus recovery where needed. Preserve input and protect
    sensitive values. Simulate invalid input and server failure, then retry without
    sending a live submission.
14. **Thank-you page.** Show a dedicated route or equivalent inline confirmation
    only after server-confirmed success, with a useful next step and truthful
    delivery or receipt information. A direct query-string visit is not proof of
    success. Reloads or duplicates must not resend or double count; keep sensitive
    information out of URLs.
15. **Privacy policy page.** Determine applicability from actual data, vendors,
    retention, contacts, transfers, rights, and jurisdictions. Require truthful,
    owner-approved content; missing facts or review are blockers. Do not invent
    legal text or claim compliance because a page exists.
16. **Terms page.** Determine applicability from the service and commercial and
    legal needs. Where applicable, use approved actual entity details, obligations,
    limits, and contacts, reachable in context. Different sites have different needs;
    unknown legal applicability is blocked, not automatically not applicable.
    This check is not legal certification.
17. **Cookie banner.** Inventory actual cookies, storage, and SDKs; assess the
    applicable jurisdiction and exemptions. Implement consent only when required,
    not as a decorative notice. Where required, block non-exempt storage, SDKs,
    and requests until a valid choice; provide accessible accept, reject, preferences,
    and easy withdrawal, honoring persisted and revoked choices. Inspect network
    and storage on fresh visit, rejection, acceptance, reload, and withdrawal.
    Necessary features must still work after rejection. A banner is not universal;
    mark an exemption only when verified. Consult current local regulator guidance
    for the deployment before implementing legal or consent behavior.
18. **Analytics installed.** Only implement an explicitly approved need, vendor,
    and event plan, after privacy and consent requirements are resolved. Never
    install tracking automatically or assume cookieless means exempt. Minimize
    data; keep field values, personal data, and secrets out of URLs and events.
    Under allowed consent, verify an intended event occurs once and is delivered,
    not merely that a script tag exists. If analytics is not needed, mark not
    applicable without setup.
19. **Real contact address.** Provide an actual verified, owner-approved business
    email or contact channel, and postal or business address when applicable or
    legally required. Do not invent contacts, harvest private addresses, or expose
    a home address. Test links or delivery only safely and with authorization; do
    not send messages merely to check.

## Verify and hand off

Prefer existing E2E, build, HTTP, and browser checks; do not add unit tests for
this playbook. On a production-equivalent build and host, check direct links and
refreshes, HTTP 404 behavior, crawler-readable metadata, assets, robots and sitemap.
Exercise mobile layout, keyboard and zoom, slow and failed form recovery, and an
authorized server-confirmed success in a safe environment. Where authorized and
applicable, inspect consent, network, storage, and event delivery. Never present a
polished screenshot as completed functionality.

Report route and environment scope, item statuses and evidence, changes, checks
actually run, and remaining blockers. Without the app, host, or required access,
static inspection is not a runtime pass. The result is scoped readiness, not a
blanket production-ready, legal, or SEO assurance.

## References

- [Google: JavaScript SEO basics](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- [Google: robots.txt introduction](https://developers.google.com/search/docs/crawling-indexing/robots/intro)
- [Google: build a sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap)
- [Open Graph protocol](https://ogp.me/)
- [W3C: image alt decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/)
- [ICO: managing consent in practice](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/how-do-we-manage-consent-in-practice/) (UK guidance; check local rules)
