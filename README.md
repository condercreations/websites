# Chris Conder / Identity Shift™ Web Project

Everything built for the Identity Shift™ masterclass funnel, the chrisconder.com one-page website, the client profile page, legal pages, brand guide, Skool covers and icons.

## Live references

| What | Link |
|---|---|
| GoHighLevel kit (latest paste-ready code for every page) | https://claude.ai/artifact/JPzJxKE3QYbiR9LQs97BGt |
| Personal website preview | https://claude.ai/artifact/6cnftk1oekfPinB6Zb6CNT |
| Funnel preview (registration / order bump / confirmation) | https://claude.ai/artifact/MfbUr85qH5eudVWRBDS7fT |
| Brand guide (design system) | https://claude.ai/artifact/TThfFVX56yiSwa3t7uuBAP |

## Folders

| Folder | Contents |
|---|---|
| `ghl-kit/` | The kit page (`index.html`) and every paste-ready block in `ghl-kit/blocks/` (`1-` to `13-`), plus previews (`p-*.html`). **This is the source of truth for what goes into GoHighLevel.** |
| `site-src/` | Funnel page sources: `registration.html`, `orderbump.html`, `confirmation.html` (bought), `confirmation-free.html` (no thanks), assets, and older versions (`*-before-*.html`, `registration-v1..v3.html`). |
| `personal-site/` | chrisconder.com one-pager. `site.html` = source, `index.html` = preview, `chrisconder-site-ghl.html` = paste file, `versions/` = v1–v10, `assets/` = photo, signature, CC initials, favicons, `tl-img*/` = timeline photos. |
| `clients/` | Client Profile page (`client-part1.html`, `client-part2.html`), form Custom CSS (`client-form-custom.css`), preview. |
| `legal-final/` | Unbranded Privacy Policy and Terms for chrisconder.com/privacy and /terms (with A2P SMS wording). |
| `legal-src/` | Original policy text taken from chrisconder.com. |
| `brand/` | Brand guide files (tokens, README, component previews). |
| `skool-cover/`, `community-logo/` | Skool covers and community icons. |
| `testimonials/` | Client result photos. |
| `wall/wall.json` | The 27 Testimonial.to testimonials with photos (used on the website). |
| `netlify-site/` | Standalone copies of the funnel pages for Netlify / AI Studio. |
| `build-scripts/` | Python/JS scripts used to build the kit from the sources (`build_kit.py`, `proofs.py`, `kit.js`, legal and client builders). Paths inside point to `/home/user/...` and the old scratchpad; adjust if re-running. |

## Brand basics

- Background `#EBEAEB` · ink `#0C090D` · gold `#F3BE53` (hover `#E5A930`) · gray `#635D5C` · borders `#D6D3D6`
- Headings and numbers: **Barlow 700**. Everything else, buttons included: **Poppins** (buttons 600, 17px).
- Buttons, pills and fields fully rounded. Title Case on all headings, pills, labels and buttons.
- Identity Shift™ always with ™.

## Funnel facts

- Live every **Tuesday, 7:00 PM CT, 75 minutes, on Zoom** (via AEvent). Countdown rolls over weekly (`build-scripts/kit.js`, `SESSION` settings).
- Steps: `/masterclass` → `/masterclass-upgrade` ($17 Identity Shift™ Challenge order bump) → `/congrats-upgraded` (bought) or `/congrats-registered` (no thanks).
- Footers link to https://chrisconder.com/privacy and /terms.
- Pages are hybrid: Code element (design) + GoHighLevel Form / Order Form + Code element.

## Still to do

- Real masterclass URL for website buttons; Skool group link; welcome video; challenge hero graphic.
- AEvent form + header script on `/masterclass`; GoHighLevel workflows; end-to-end test.
- Call booking survey, disqualification, booking and call confirmation pages.
