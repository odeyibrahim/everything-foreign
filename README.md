# PrinceWays — Winnipeg site (multi-page, static)

`site/` is the deployable folder (HTML/CSS/JS, no dependencies). `tools/` has helper scripts (Python 3). `docs/BRIEF.md` holds scope, maintenance model and guardrails.

## Deploy
1. Netlify → Add new site → Deploy manually → drag in the **whole project folder** (`netlify.toml` publishes `site/`), or push to GitHub and connect the repo.
2. **Confirm forms are live (don't skip):** Netlify → Forms should list **quote** and **notify**. If empty: Site configuration → Forms → enable form detection → redeploy. Add Forms → Form notifications → Email → your inbox.
3. Run `python3 tools/check.py https://YOUR-SITE.netlify.app --test-submit`, then confirm the test quote appears under Forms → quote (and in your email). Delete it.
4. Domain: point Namecheap DNS to Netlify. **Renew before 29 Jan 2027**, turn on auto-renew.

## Preview locally
`python3 tools/serve.py` → http://localhost:8000 (forms only work once deployed).

## Owner edits
- **Email, hours, WhatsApp, phone:** `site/site-config.js` (shows immediately). Run `python3 tools/build.py` as well so the HTML/search results match. Also update the Forms notification email in Netlify.
- **Shared wording / page copy:** `tools/build.py`, then `python3 tools/build.py`. Or edit the generated HTML directly (but a later build overwrites it).
- **Photos:** now loaded from Unsplash. Run `pip install pillow && python3 tools/images.py` to self-host them (faster, no third party, stricter security). With real job photos: `python3 tools/images.py ~/photos` (files named haulage, moving, logistics, landscaping, cleaning).

## Before going live
- [ ] Confirm domain (build assumes `https://princeways.com`; change `SITE` in `tools/build.py`, rebuild)
- [ ] Working inbox for the email in `site-config.js`
- [ ] Canadian number → `site-config.js`
- [ ] Privacy page reviewed (PIPEDA; CASL consent is on the notify checkbox)
- [ ] Self-host photos (`tools/images.py`); replace stock with real photos when available
- [ ] Google Business Profile (service-area), Search Console + Bing, submit `/sitemap.xml`
- [ ] Redirect/noindex the old Nigeria prototype
