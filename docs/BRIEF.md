# PrinceWays — Build Brief & Working Skill

**Client:** Prince Ezike ("African Prince") · **Brand spelling:** PrinceWays (confirm once — prototype used PrinceWays)
**Market:** Winnipeg, Manitoba, Canada (primary) · Ontario routes on request (research noted)
**Agreed price:** ₦250,000 — comprehensive build, extras activated/quoted when the business launches
**Tagline (client's own words):** "Bringing the world to your doorstep"

## 1. What the client actually asked for (from the Dec 2026 thread)

- Research Winnipeg moving/logistics companies, then build a site modelled on what leaders do
  (checked: alliedvanlines.ca, metropolitanlogistics.ca, uhaul.com, rollys.com) — pattern, not copied text/images.
- Service order is a hard instruction: **Haulage → Moving → Logistics up top; Car Rental pushed down to "Coming Soon."**
- Added later: **Landscaping** and **Cleaning (commercial & private)** sections.
- **Simple site, nothing complex.** New business, no sales yet. "The clients call and we schedule them. No drama."
  → No calendar/availability engine, no accounts, no payments in v1.
- Quote form should **end on WhatsApp** — but he has no Canadian number yet (he's based in Nigeria, visits Canada).
  Build the form now with a placeholder config; wire the number at launch.
- Pre-launch business: "Thinking to start", no fleet/inventory/documentation yet. Site must look established
  without fabricating facts (see §7 guardrails).
- Domain lives on **Namecheap, expires 29 January** — verify renewal and point DNS to the host before expiry.

## 2. Approach — senior dev + award-level designer, applied to a ₦250k relationship build

**Senior-dev discipline:** this price cannot absorb scope creep or dependency churn, so the stack is chosen
for *survival*, not novelty:

- **Static site, zero build step, zero dependencies** (`index.html` + `styles.css` + `script.js` + `site-config.js`).
  No WordPress, no plugins, no framework version to break — this is what makes "no recurring update costs" true.
- **Host anywhere cheap:** Netlify (current prototype host) / GitHub Pages / Cloudflare Pages. Client owns
  domain (Namecheap) and repo — no lock-in, which is itself a trust signal.
- **One config file** (`site-config.js`) holds WhatsApp number, email, phone display, hours. Activating
  WhatsApp at launch = editing one line, no developer needed.
- Form is client-side: validates, generates a `#PW-####` reference (kept from the prototype), and hands off
  to WhatsApp (`wa.me`) or email (`mailto`). No server, no database, nothing to patch or breach.

**Designer discipline (Awwwards standard ≠ busy):** one signature moment, restraint everywhere else.

- Signature: animated prairie route line with a travelling dot across the hero + oversized outlined
  "PRINCEWAYS" wordmark. It tells the moving story before a word is read.
- Type-led hierarchy (Space Grotesk display / Inter body), warm paper + ink navy + one orange accent,
  generous whitespace, numbered service cards (01 Haulage / 02 Moving / 03 Logistics) in the client's order.
- Motion with purpose only: scroll reveals, marquee of services, button hovers. `prefers-reduced-motion` respected.
- Real copy (from competitor research) from day one — no lorem ipsum, so handover matches what was sold.

## 3. Positioning — what this site does better for the visitor

Winnipeg competitors mostly bury the ask in dated templates and 10-field quote funnels. PrinceWays wins on:

1. **Clarity in 5 seconds** — one promise ("Bringing the world to your doorstep"), one primary action (free quote), services in priority order above the fold.
2. **Transparent itemised quotes** — borrowed from Allied/Metropolitan's best pattern, promised in copy everywhere ("no hidden fees"). Most local sites hide pricing until a call.
3. **One-stop under one roof** — haulage + moving + logistics + landscaping + cleaning. Competitors force customers to juggle three companies.
4. **WhatsApp-fast contact** — form ends on WhatsApp/email with a reference number; low friction the moment his Canadian line is live.
5. **Speed** — static pages load near-instantly vs. bloated WordPress competitors (5–8s). Visitors feel the difference before reading a word.

Pitch line: *"Your competitors have websites. You'll have one that actually brings you customers."*

## 4. Build scope (₦250k)

**In:** single-page site (hero, Haulage/Moving/Logistics, how-it-works, landscaping, cleaning, areas,
why-us, car-rental coming-soon with notify capture, quote form → WhatsApp/email, FAQ, footer);
responsive; on-page SEO (meta/OG/JSON-LD/sitemap/robots); Netlify-ready (`netlify.toml`); owner config file; README handover guide.

**Out (quoted as extras when operations start — client's own framing: "when we start doing business… we can proceed to negotiate"):**
online payments, booking calendar/availability, accounts, blog/CMS, fleet pages for car rental,
Ontario expansion pages, CRM/email marketing, photography shoots.

## 5. Ongoing maintenance model ("no recurring costs" — honestly structured)

- **Included:** 30-day bug-fix window post-launch (defects in what was built, not new requests).
- **Extras rate-card (agree before first extra):** content edits per change; WhatsApp number activation
  (15-min config change — do it free at handover if timed with launch week); new section/page; car-rental launch.
- **Annual optional health check:** link/image check, domain-expiry reminder (Namecheap, Jan 29), config audit.
- **Client-owned:** domain, hosting, repo. Renewals are his accounts, his dates — flagged in README, never a surprise.

## 6. Owner self-management (developer unavailable ≠ stuck)

- **Contact details:** edit `site-config.js` only (commented in plain English at the top of the file).
- **Text/prices/hours:** well-commented HTML sections; a careful non-dev can change wording safely.
  Git keeps every version — mistakes are one-click reversible.
- **Handover kit:** README with deploy steps (Netlify drag-folder or GitHub push), "how to change X" list,
  and the Jan-29 domain warning. Optional ≤10-min walkthrough video.
- **Honest limit:** static HTML isn't a CMS. For a pre-launch business whose content barely changes, that's a
  feature (nothing to hack, update or subscribe to). If he later wants browser editing, bolt on a git CMS
  (Decap/Tina) as a quoted extra — never silently.

## 7. Guardrails / risks

- **Don't fabricate:** no fake reviews, fleet counts, years-in-business, or "partner" logos. U-Haul is worded
  honestly ("truck rentals available through U-Haul — we'll help you book the right size") until a real
  arrangement exists. Update copy the day real facts (number, vehicles, insurance, registration) exist.
- **Placeholders tracked in README:** WhatsApp number, phone display, domain spelling, business registration.
- **Scope anchor:** ₦250k = this brief. Anything beyond (calendar, car-rental fleet pages, Ontario pages)
  is an extra — quoted, agreed, then built. This protects both sides at the renegotiation he already anticipates.
- **Payment terms:** confirm the split at ₦250k in writing before starting (50% start / 50% launch was the ₦300k term).

## 8. Handover checklist

- [ ] Site live on Netlify; Namecheap DNS pointed; domain renewal confirmed before 29 Jan
- [ ] `site-config.js` reviewed with client (email/phone correct; WhatsApp blank until line exists)
- [ ] Quote form phone-tested (WhatsApp share + email paths)
- [ ] Repo access transferred to client-owned account
- [ ] README + this brief delivered; 30-day bug-fix start date noted
- [ ] Extras rate-card shared

---
## Build notes (v2, multi-page) — what changed vs. the sections above
- **Structure:** now multi-page static (`/`, five service pages, `/quote/`, `/privacy/`, 404, thank-you), generated by `tools/build.py`; deploys with no build step. Design follows princeways.netlify.app (warm paper, light DM Sans/Inter), contrast-corrected.
- **Inquiries:** Netlify Forms (quote + notify) replace mailto/WhatsApp-only. WhatsApp activates by setting `whatsappNumber` in `site/site-config.js`. Inquiries are read in Netlify > Forms (+ email notification).
- **Photos:** the five service photos from the prototype are used (client asked for pictures). They load from Unsplash until `python3 tools/images.py` self-hosts them; swap in real job photos with `python3 tools/images.py ~/photos`. Stock photos imply no real fleet: keep alt text generic and replace them when real ones exist.
- **Not built (quoted extras):** inline editor / admin inbox (Muyi-style), booking calendar, Ontario pages, car-rental fleet pages.
- **Honest-claims rule still applies:** no "now serving / daily work / insured / partner" claims until true. U-Haul is referenced only as "a rental provider such as U-Haul", with a non-affiliation line.
- **Scope terms:** ₦250k agreed; confirm the payment split in writing (the 50/50 split was written for ₦300k).

## Build notes (v3) — hierarchy, motion, mobile
- **Hierarchy:** display headings stay light (300); card titles, step titles and FAQ questions are 600; small uppercase "kicker" labels sit above section headings; intro paragraphs are 1.2rem. Blue is now the single primary action colour; ghost buttons are secondary.
- **Dark band:** one dark section per page ("How it works" / "How a quote works") plus the footer, to give the calm paper layout some weight.
- **Mobile quote button:** the header shows a short "Quote" button at every width (v2 hid it under 560px), and a floating "Get a free quote" button appears on phones/tablets, stepping aside near the footer and closing call-to-action.
- **Hero reassurance line:** "Itemised quotes · One coordinator per job · Based in Winnipeg".
- **Motion (GSAP + ScrollTrigger + Lenis), same recipe as Muyi10:** self-hosted and version-pinned in `site/vendor/` (no CDN, CSP unchanged). Lenis runs only for mouse/trackpad, never for touch or reduced-motion, pauses while the menu is open, and in-page links still glide, update the URL and move focus. Header steps aside on scroll down and returns on scroll up or keyboard focus. One signature moment: the route line on the home page draws as you scroll and lights Haulage, Moving, Logistics in turn. Other motion: headline word reveal, content rises in once, photos wipe open and drift on desktop.
- **Safety net:** content is real HTML. `js-flag.js` opts the page into motion only when reduced-motion is off; if the libraries fail or are blocked, `motion.js` switches itself off and everything is visible. Tested: no JS, reduced motion, libraries blocked.
- **Licence:** GSAP 3.15.1 is under GreenSock's "Standard no charge" licence (gsap.com/standard-license). Confirm it covers a client site like this before launch; Lenis is MIT.
- **Fixes found while testing in a real browser:** WhatsApp buttons were visible with no number set (CSS overrode `hidden`), and the footer's bottom row was misaligned; both fixed.

## Build notes (v3.1) — supplied logo + Muyi10 site editor
- **Logo:** client's supplied artwork (blue globe/arrows + crown + PRINCEWAYS) processed from the attached PNG: beige paper keyed to transparency (`site/logo.png`, full lockup, used on a light plate in the dark footer so its dark wordmark stays readable), globe-only crop (`site/globe.png`, header lockup next to the wordmark), globe crop also replaces the apple-touch icon. Home-page structured data logo now points at `/logo.png`. Clean source files (vector/transparent) should replace these rasters when the client supplies them.
- **Site editor (port of Muyi10's, owner-requested):** password-gated inline editor on every page (`site/editor.js` + `editor.css`, generated by `build.py` foot/head). Same core schemes as Muyi10 — SHA-256(salt:pw) password stored in localStorage (`pw_ed_v3`), HTML sanitiser on commit (em/strong/br/safe links only), canvas image shrink before storing, per-element text-size zoom, add/delete paragraph — adapted to a multi-page generated site: elements are keyed by page + DOM order, edits apply per-browser, and **Export page** downloads the current page with edits baked in (editor UI stripped, motion word-spans unwrapped) for upload to the host. Not ported: staff role, posts manager, Google-Fonts picker (CSP is self-hosted fonts only). Editor CSS forces reveal-animated content visible while editing so nothing is hidden behind ScrollTrigger states.
- **Scope note:** this was the "inline editor (Muyi-style)" listed as a not-built extra in v2; it is now built at the owner's request. Ongoing hosting of edits remains the export-and-upload step until/unless a hosted CMS is quoted.
