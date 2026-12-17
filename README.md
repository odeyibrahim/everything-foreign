# PrinceWays — Winnipeg site (multi-page, static, v3)

`site/` is the deployable folder (HTML/CSS/JS, no build step on the server). `tools/` has helper scripts (Python 3). `docs/BRIEF.md` holds scope, maintenance model, guardrails and the v2/v3 build notes.

## Deploy
1. Netlify → Add new site → Deploy manually → drag in the **whole project folder** (`netlify.toml` publishes `site/`), or push to GitHub and connect the repo.
2. **Confirm forms are live (don't skip):** Netlify → Forms should list **quote** and **notify**. If empty: Site configuration → Forms → enable form detection → redeploy. Add Forms → Form notifications → Email → your inbox.
3. Run `python3 tools/check.py https://YOUR-SITE.netlify.app --test-submit`, then confirm the test quote appears under Forms → quote (and in your email). Delete it.
4. Domain: point Namecheap DNS to Netlify. **Renew before 29 Jan 2027**, turn on auto-renew.

## Preview locally
`python3 tools/serve.py` → http://localhost:8000 (forms only work once deployed). Test on a phone as well as a desktop: the smooth scroll runs on desktop only.

## Owner edits
- **Email, hours, WhatsApp, phone:** `site/site-config.js` (shows immediately). Run `python3 tools/build.py` as well so the HTML/search results match. Also update the Forms notification email in Netlify.
- **Shared wording / page copy:** `tools/build.py`, then `python3 tools/build.py`. Or edit the generated HTML directly (but a later build overwrites it).
- **Photos:** loaded from Unsplash until you run `pip install pillow && python3 tools/images.py` (self-hosts them: faster, no third party, stricter security). With real job photos: `python3 tools/images.py ~/photos` (files named haulage, moving, logistics, landscaping, cleaning).
- **Colours / type:** the tokens at the top of `site/styles.css`. After changing colours run `python3 tools/contrast.py` (all pairs must stay at 4.5 or better).

## Motion layer (new in v3)
- `site/motion.js` plus `site/vendor/` (GSAP, ScrollTrigger, Lenis; version-named so they can be cached for a year). Nothing loads from a CDN.
- To switch all motion off: delete the `<script ... motion.js>` line in `foot()` in `tools/build.py` (and the three `/vendor/` scripts) and rebuild; the site stays fully usable.
- To upgrade a library: replace the file in `site/vendor/`, change its file name in `VENDOR` in `tools/build.py` and in `tools/check.py`, rebuild, test.

## Site editor (owner, from Muyi10 — added with the logo)
- Every page footer has a discreet **Site editor** text link (bottom row, next to Privacy). First click walks through setting a password (8+ chars, stored hashed in that browser only — same SHA-256 salt scheme as Muyi10); later visits unlock with it. **Lock** in the toolbar ends the session. The link is hidden while the editor is unlocked.
- In edit mode: click any heading/paragraph/list item to type (only safe formatting survives: emphasis, bold, links), click a photo **or the logo** to replace it (auto-resized), `+ Paragraph` adds one after the selected text, `− Paragraph` deletes the selected one, `A−/A+` resize the selected text.
- Edits save in **that browser** (localStorage, key `pw_ed_v3`). They are *not* live for visitors until you click **Export page**, download that page's HTML, and replace the file on the host (e.g. `moving.html` → `site/moving/index.html`). **Reset edits** discards browser edits (password kept).
- The supplied artwork is used as-is: globe mark (`site/globe.png`, cropped from it) + wordmark in the header, full lockup (`site/logo.png`, background removed) on a light plate in the footer; globe crop also sets the apple-touch icon. To swap artwork later, use the editor's image replace, or regenerate from `tools/build.py` assets.
- Known limits: single admin password (no staff role/portable accounts — Muyi10's posts & Google-Fonts picker are not ported: this site has no posts and its CSP only allows self-hosted fonts). Editing is per-browser until exported — same model as Muyi10.

## Before going live
- [ ] Confirm domain (build assumes `https://princeways.com`; change `SITE` in `tools/build.py`, rebuild)
- [ ] Working inbox for the email in `site-config.js`
- [ ] Canadian number → `site-config.js`
- [ ] Privacy page reviewed (PIPEDA; CASL consent is on the notify checkbox)
- [ ] Self-host photos (`tools/images.py`); replace stock with real photos when available
- [ ] Confirm GSAP's licence suits this use (gsap.com/standard-license)
- [ ] Look at the site on a real phone and a desktop browser
- [ ] Google Business Profile (service-area), Search Console + Bing, submit `/sitemap.xml`
- [ ] Redirect/noindex the old Nigeria prototype
