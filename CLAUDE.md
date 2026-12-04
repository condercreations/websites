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

- Live every **Tuesday 7:00 PM CT, 75 min, on Zoom**, run through **AEvent**. Countdown rolls over weekly (`SESSION` in `kit.js`). Labels read "Live Tuesday" / "Live Today".
- Steps: `/masterclass` → `/masterclass-upgrade` ($17 Identity Shift™ Challenge: 3-day mini course, private Skool community, replay, bonuses Reality Design Masterclass + Money Magnet Meditations™) → `/congrats-upgraded` (bought) or `/congrats-registered` (no thanks).
- Hero pill: "Free Live Masterclass For High-Achievers Earning $5K+/Mo" (two set lines on phones).
- Legal: one unbranded set at https://chrisconder.com/privacy and /terms (`legal-final/`), linked from every footer.

## Personal site (chrisconder.com)

- `personal-site/site.html` is the source; `chrisconder-site-ghl.html` the paste file; versions v1–v10 in `personal-site/versions/`. Logo = Chris's signature; favicon = gold CC initials on black. No Identity Shift bolt on the personal site.
- Masterclass button URL is a placeholder (`go.chrisconder.com/masterclass`) until the funnel is live.

## Open items

- Real masterclass URL; Skool group link; welcome video; challenge hero graphic; higher-res timeline photos.
- AEvent form + header script on `/masterclass`; GoHighLevel workflows; end-to-end test.
- Call booking flow: survey, disqualification page, booking page, call confirmation page.
- **Reminder for Chris:** when the booking flow is built, offer custom CSS styling for the GoHighLevel **calendar** (booking widget) and the **calendar form**, matching the brand (rounded fields, gold `#F3BE53` buttons, Barlow/Poppins). Same approach as `clients/client-form-custom.css`.

## Saving work

After each round of changes, commit with a clear message and push, so other chats see it.
