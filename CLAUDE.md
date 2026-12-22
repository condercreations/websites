# Project brief for Claude

This repository holds all web work for Chris Conder (Conder Creations LLC): the Identity Shift™ masterclass funnel, the chrisconder.com one-page website, the client profile page, legal pages, brand guide, Skool covers and icons. Read `README.md` for the folder map.

## Working rules

- **Title Case** on every heading, pill, label, chip, button and table row. Body sentences stay in sentence case.
- Always write **Identity Shift™** with the ™ in text.
- Brand: background `#EBEAEB` (flat, no section bands or glows), ink `#0C090D`, gold `#F3BE53` (hover `#E5A930`), gray `#635D5C`, borders `#D6D3D6`. Headings, prices, stats in **Barlow 700**; everything else, buttons included, in **Poppins** (buttons 600 at 17px). Buttons, pills and fields fully rounded. Photos on the left of text. Center everything on phones.
- Gold is never small text on the light background; text on gold is always ink.
- Chris prefers being shown a preview before big changes, and wants past versions kept (see `personal-site/versions/`).
- Don't invent testimonials, results or numbers. Use only what Chris supplied.

## How pages reach GoHighLevel

- `ghl-kit/blocks/` holds the paste-ready code for every page; `ghl-kit/index.html` is the kit page (published at https://claude.ai/artifact/JPzJxKE3QYbiR9LQs97BGt).
- Funnel pages are hybrid: **Code (Part 1) → GoHighLevel Form / Order Form → Code (Part 2)**. GoHighLevel forms render in their own frame, so form styling goes in the form builder's **Custom CSS** (see `clients/client-form-custom.css`, scoped with `#_builder-form#_builder-form`).
- Images in code: photo, logo and signature are embedded as data URIs (`build-scripts/imgs.json`); client photos load from GoHighLevel media links (`files.leadconnectorhq.com`).
- Kit build: sources in `site-src/` → `build-scripts/build_kit.py` (uses `kit.js`, `ghlform.css`) → `ghl-kit/blocks/`. Script paths point at `/home/user/...` and an old scratchpad; fix paths before re-running.

## Funnel facts

- Live every **Tuesday 7:00 PM CT, 75 min, on Zoom**, run through **AEvent** (campaign wtl `jHpHZt8EWLcl7Iy`). Countdown rolls over weekly (`SESSION` in `kit.js`). Day/time labels are shown in the VIEWER's own time zone by kit.js (e.g. Sydney sees "Wednesday 12:00 PM AEDT"); countdown and calendar links are absolute times, correct everywhere.
- **Launched Dec 2026.** Registration uses the branded **AEvent form** (`1b-registration-aevent-form.html`), not a GHL form. AEvent redirects to `/masterclass-upgrade`, tags `webinar_registered` in GHL, fills join link/time/UTM fields, and sends Meta **CompleteRegistration via AEvent CAPI** (server-side). GHL CAPI handles Purchase/Schedule. No browser Meta event snippets on any page; pixel PageView only (funnel Head).
- Page headers: `/masterclass` = AEvent registration script (+ GHL External Tracking in Footer, form Track switch OFF). `/masterclass-upgrade`, `/congrats-upgraded`, `/congrats-registered` = AEvent confirmation + audience tracking scripts.
- Order form pre-fill: AEvent form saves name/email/phone to localStorage `is_reg` (2h); order bump Part 2 fills the GHL Order Form; confirmation pages clear it.
- Opt-in reporting: Funnel Stats `/masterclass-upgrade` unique views ÷ `/masterclass` unique views; exact count = `webinar_registered` tag.
- 7-day 100% money-back guarantee on the order bump (refunds via chris@chrisconder.com, no questions asked).
- Steps: `/masterclass` → `/masterclass-upgrade` ($17 Identity Shift™ Challenge: 3-day mini course, private Skool community, replay, bonuses Reality Design Masterclass + Money Magnet Meditations™) → `/congrats-upgraded` (bought) or `/congrats-registered` (no thanks).
- Hero pill: "Free Live Masterclass For High Achievers Earning $5K+/Mo" (two set lines on phones).
- Legal: one unbranded set at https://chrisconder.com/privacy and /terms (`legal-final/`), linked from every footer.

- **/join (Dec 2026, direct-to-cart pitch):** kit block 36. AEvent Page Tracking in Header; redirects to https://skool.com/identityshift once AEvent's tracking call (app-api.aevent.com/pixel) finishes, min 2 s, max 8 s. AEvent identifies visitors ONLY via `?r=<registrant uuid>` in the URL (no cookies), so links must be `https://chrisconder.com/join?r={{!subscriber-uuid!}}`; AEvent audience "Visited CTA" (was "Visited Booking Page") now watches chrisconder.com/join; tag webinar_cta_visited at +2h15. "Present During Pitch" = present at minute 50, tag webinar_pitched fires live at +50 min.
- **General booking funnel (rebuilt Dec 2026 in the audit style):** `/shift` short training + GHL form (kit 30/31), `/training` VSL + GHL calendar (32/33, holiday banner hard-coded: ends Dec 31), `/success` booked page with video, steps, calendar buttons from GHL appointment merge fields, FAQ (34), `/next` 3-option not-a-fit page replacing the old survey (35). Sources `site-src/book-*.html`, scripts `build-scripts/make_book.py` + `build_book.py`. Old live pages saved in `booking/old-live/`.
- **Identity Audit pages (built Dec 2026):** attendee booking page `chrisconder.com/offer` (kit blocks 20/21), confirmed `chrisconder.com/confirmed` (22), not-a-fit `chrisconder.com/next-steps` (23). Offer: 8 spots per masterclass, switches to the new masterclass at midnight CT on Tuesday; countdown to the following Tuesday 7 PM CT; bonuses list, $25 "Money Where My Mouth Is" guarantee. Triage call = "Identity Shift™ Consult", booked in a pop-up on `/next-steps` (no separate consult page).

## Personal site (chrisconder.com)

- `personal-site/site.html` is the source; `chrisconder-site-ghl.html` the paste file; versions v1–v10 in `personal-site/versions/`. Logo = Chris's signature; favicon = gold CC initials on black. No Identity Shift bolt on the personal site.
- Masterclass buttons link to https://chrisconder.com/masterclass.

## Open items

- Welcome videos for both confirmation pages (currently hidden: remove the `.vframe,.vnote{display:none}` line in `site-src/confirmation*.html` and rebuild). Higher-res timeline photos.
- Optional: add `fbclid` Query field in AEvent registration settings for better Meta match quality.
- Call booking flow: survey, disqualification page, booking page, call confirmation page.
- Webinar slides: see `SLIDES.md` (brief for building the deck in the funnel style).
- **Reminder for Chris:** when the booking flow is built, offer custom CSS styling for the GoHighLevel **calendar** (booking widget) and the **calendar form**, matching the brand (rounded fields, gold `#F3BE53` buttons, Barlow/Poppins). Same approach as `clients/client-form-custom.css`.

## Saving work

After each round of changes, commit with a clear message and push, so other chats see it.
