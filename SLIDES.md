# Webinar Slides Brief: Identity Shift™ Masterclass

Read this first, then `CLAUDE.md`. Goal: build Chris's live masterclass slide deck in the **same look as the funnel pages** (see `site-src/registration.html`, `site-src/orderbump.html`, `site-src/audit-book-alt2.html` and the brand guide in `brand/`).

## Format to deliver
- **Editable PowerPoint (.pptx), 16:9 (13.333 × 7.5 in)**, built with python-pptx. Also export a **PDF** backup.
- Chris will **import the .pptx into Google Slides** to present (Barlow and Poppins are Google Fonts, so they render there). Use only those two fonts.
- Put the finished files in the repo under `slides/` and commit + push. Also hand the user the files directly.
- **Time matters: ship a complete, clean deck first, polish second.**

## The #1 rule
**One sentence per slide** (Chris's script). Big text, lots of space. Never paragraphs. If a sentence is long, still one slide, smaller size.

## Brand
- Background **#EBEAEB** (light gray), text **#0C090D** (ink), accent **#F3BE53** (gold, hover/darker #E5A930 / #C9A84C), muted text **#635D5C**, lines **#D6D3D6**, white cards **#FFFFFF**.
- Headings and big statements: **Barlow Bold (700)**, tight letter-spacing. Body/labels: **Poppins** (400/500/600).
- Highlight 1–3 key words per slide in **gold italic Barlow** (same as the pages, e.g. "Lock In Your *Exclusive Bonuses*").
- Small labels/pills: **black rounded pill, gold uppercase Poppins 700, wide letter-spacing** (like "FREE LIVE MASTERCLASS").
- **Title Case** on headings, pills, labels and buttons. Always write **Identity Shift™** with the ™ (also Identity Audit™, Identity Thermostat™, Money Magnet Meditations™).
- Rounded corners on cards (≈ 0.25 in), soft shadows. Flat backgrounds, no gradients except the gray "offer card" (#6E6766 → #4A4544) used for the offer/stack slides.

## Slide templates to use
1. **Statement** (default): gray bg, one sentence centered, Barlow 700, 44–60 pt, gold italic on the key phrase.
2. **Section divider**: black (#0C090D) bg, small gold pill label on top (e.g. "SECRET #1"), big white Barlow headline.
3. **Proof / client result**: photo on the left in a rounded card, right side: small label "CLIENT RESULT · NAME", big Barlow result line (e.g. "$60K → $100K+/Month"), one short sentence.
4. **Quote / testimonial**: white rounded card, avatar + name + 5 gold stars, 1–2 line quote.
5. **Framework / diagram** (Identity → State → Behavior → Results, Identity Thermostat™, Mirror Principle): simple shapes in brand colors, gold accents.
6. **Offer stack**: gray offer card with check-mark rows (gold circle ✓), value on the right, total at the bottom.
7. **Call to action**: big headline, gold rounded "button" shape with the URL **chrisconder.com/offer**, small line "Only for the next 8 people to book a call and join."
8. **Host intro**: Chris's photo + name "Chris Conder" + "Founder, Identity Shift™" + signature image.

## Assets
- Logo (Identity Shift™ wordmark, transparent PNG): https://assets.cdn.filesafe.space/8oMxiaPjZindCweKufNj/media/6a9e30c24ea183e872a45089.png
- Chris photo: `personal-site/assets/chris.jpg`  · Signature: `personal-site/assets/signature.png`
- Client faces strip (transparent PNG): `site-src/assets/client-faces.png`
- Client result photos (public URLs):
  - Brett ($60K → $100K+/month): https://files.leadconnectorhq.com/file/6a24158cfc95b2454998ee86/brett-henry.png
  - BJ ($1.5M+ in deals closed in 10 days): https://files.leadconnectorhq.com/file/6b11b626ab9c968c9ca815dd/bj-bucchino-photo.jpg
  - Dylan ($10K → $40K in a month): https://files.leadconnectorhq.com/file/6b11b671927691569c59cedd/dylan-legendre-photo.jpg
  - Aaron (procrastination & self-doubt → $8K/month in commissions): https://files.leadconnectorhq.com/file/6b11b7d30997e861a86ed4f2/aaron-saunders-photo-compressed.jpg
  - Kyle (a real difference in business and mindset): https://files.leadconnectorhq.com/file/6b11b8743abd658855ed302e/kyle-smart-photo-2.jpg
  - Grant (more earning opportunities than ever): https://files.leadconnectorhq.com/file/6b11cd79ef302ee7b0c69241/1610310212529.jpeg
- 27 written testimonials with avatars: `wall/wall.json` (fields: name, title, body[], img as data URI). Skip the plant-medicine retreat ones (Jared, Thea Karlsson, Melissa Jones, Chad Renslow, Chad Heffelfinger, Cally Carroll).
- Challenge product images: `site-src/assets/challenge-video-thermostat.png`, `workbook-accountability.png`, `challenge-zoom-call.png`.
- Any images Chris pastes into the chat override these.

## The offer (for the pitch / stack slides)
**Core promise:** Shift your identity in 30 days or less, with continued coaching and support to help you make the shift stick.

**Core program:** 8 weeks of access to Identity Shift™ · 30-Day Identity Shift™ Accelerator · Live group coaching and accountability · Private Identity Shift™ community · Personalized implementation playbook.

**Masterclass bonuses:** 10 additional months of access free (12 months total) · Private Kickoff Call with Chris (map out your first steps and plan one-on-one) · Private Graduation Call with Chris (review results, next steps) · 2027 Battle Plan Workshop (create your personalized playbook for winning the year in 2027) · Save up to 20% (pay-in-full saves $600) · Easy Pay options from $650.

**Packages:** Premium (group): $2,600 total · $2,000 paid in full · 2 × $1,300 · 4 × $650. VIP (private): everything in Premium + 4 one-on-one sessions with Chris in the first 8 weeks · $4,600 · $4,000 paid in full · 2 × $2,300 · 4 × $1,150. (Only show prices if Chris's script does.)

**Guarantee:** "Money Where My Mouth Is": if you qualify, attend your Identity Audit™ and we decide we can't help you, Chris personally pays you $25 for your time.

**Scarcity:** only 8 spots per masterclass; offer ends 7 days after the masterclass or when spots fill.

**CTA:** Book your Identity Audit™ at **chrisconder.com/offer**.

## Working order (for speed)
1. Read Chris's script + Russell Brunson's Perfect Webinar deck he pastes. Keep Russell's structure (origin story, the one big domino, 3 secrets, the stack, the close), Chris's words.
2. Split the script into one sentence per slide; pick the template per slide.
3. Build the .pptx with python-pptx (embed images; set fonts to Barlow / Poppins).
4. Render a few slides to PNG to check (e.g. LibreOffice → PDF → images) and fix overflow.
5. Deliver .pptx + PDF, commit to `slides/`, push.
