# Builds the Identity Audit pages (attendee booking, confirmed, next steps) from the funnel's shared design.
import re, json, html as H
SRC = '/home/user/site-src/'
base = open(SRC + 'confirmation-free.html').read()
head = base.split('</head>', 1)[0]
foot = re.search(r'<footer>.*?</footer>', base, re.S).group(0)

CHECK = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 6 9 17l-5-5"/></svg>'
ALERT = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 8v4M12 16h.01"/></svg>'
STAR5 = '<span class="ab-stars" aria-label="5 stars">' + ''.join('<i>&#9733;</i>' for _ in range(5)) + '</span>'

CSS = """
/* ===== Identity Audit pages ===== */
.ab-banner{background:#0C090D;color:#fff;text-align:center;padding:11px 16px;font-size:14px;font-weight:500;display:flex;justify-content:center;align-items:center;gap:12px;flex-wrap:wrap}
.ab-banner b{display:inline-block;line-height:1.5;background:#F3BE53;color:#0C090D;font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;border-radius:999px;padding:6px 14px}
.ab-banner b::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:#0C090D;margin-right:8px;vertical-align:1px}
.ab-hero{padding:56px 0 34px!important;text-align:center}
.ab-hero .eyebrow{display:inline-block!important;line-height:1.5}
.ab-hero .eyebrow::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:#F3BE53;margin-right:9px;vertical-align:1px}
.ab-hero h1{max-width:860px;margin:18px auto 0}
.ab-hero .lede{max-width:600px;margin:20px auto 0;text-align:center}
.ab-hero .lede b{color:var(--ink)}
.ab-cal-top{padding:0 0 8px!important}
.ab-trust{padding:30px 0 10px!important;text-align:center}
.ab-rating{display:inline-flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:8px 10px;font-size:15px;color:var(--muted)}
.ab-rating b{color:var(--ink);font-weight:600}
.ab-stars{display:inline-flex;gap:3px}
.ab-stars i{font-style:normal;width:22px;height:22px;border-radius:4px;background:#F3BE53;color:#0C090D;display:grid;place-items:center;font-size:13px;line-height:1}
.ab-pills{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:16px}
.ab-pills span{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:9px 16px;font-size:14px;font-weight:600;color:var(--ink)}
.ab-pills span::before{content:"";width:7px;height:7px;border-radius:50%;background:#F3BE53}
.ab-heads{padding:28px 0 90px!important}
.ab-note{max-width:760px;margin:0 auto;display:flex;gap:16px;align-items:flex-start;background:#fff;border:1px solid rgba(243,190,83,.6);border-radius:20px;padding:20px 24px;font-size:15.5px;line-height:1.6;color:var(--muted);box-shadow:0 20px 50px -34px rgba(201,168,76,.6)}
.ab-note svg{flex:0 0 22px;color:#C9A84C;margin-top:2px}
.ab-note b{color:var(--ink)}
.ab-ph{background:rgba(243,190,83,.28);border-radius:6px;padding:0 5px;color:#7A5410;font-weight:600}

.ab-cd{margin:30px auto 0;text-align:center}
.ab-cd-lab{font-size:12px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--muted);margin-bottom:12px}
.ab-cd-row{display:inline-flex;align-items:center;gap:10px}
.ab-cd-row div{min-width:78px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:12px 10px 10px;box-shadow:0 16px 40px -28px rgba(12,9,13,.35)}
.ab-cd-row b{display:block;font-family:'Barlow',sans-serif!important;font-size:38px;font-weight:700;line-height:1;color:var(--ink)}
.ab-cd-row small{display:block;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);margin-top:6px}
.ab-cd-row em{font-style:normal;font-family:'Barlow',sans-serif!important;font-size:28px;font-weight:700;color:#C9A84C}
.ab-offer{padding:40px 0 10px!important}
.ab-offer-card{max-width:760px;margin:0 auto;border-radius:28px;padding:40px 40px 34px;background:linear-gradient(160deg,#6E6766 0%,#635D5C 45%,#4A4544 100%);color:#fff;box-shadow:0 40px 80px -40px rgba(0,0,0,.45);position:relative;overflow:hidden}
.ab-offer-card::before{content:"";position:absolute;inset:0;background:radial-gradient(60% 45% at 50% 0%,rgba(243,190,83,.28),transparent 70%);pointer-events:none}
.ab-offer-card h2{color:#fff;font-size:clamp(28px,3.2vw,38px);position:relative}
.ab-offer-card .eyebrow{position:relative}
.ab-offer-list{list-style:none;padding:0;margin:26px 0 0;display:flex;flex-direction:column;gap:14px;position:relative}
.ab-offer-list li{display:flex;gap:14px;align-items:flex-start;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:14px 18px}
.ab-offer-list i{flex:0 0 26px;width:26px;height:26px;border-radius:50%;background:#F3BE53;color:#0C090D;display:grid;place-items:center;margin-top:2px}
.ab-offer-list b{display:block;font-family:'Barlow',sans-serif!important;font-size:19px;font-weight:700;color:#fff}
.ab-offer-list span{display:block;font-size:14.5px;line-height:1.55;color:rgba(255,255,255,.78);margin-top:2px}
.ab-guar{max-width:760px;margin:22px auto 0;display:flex;gap:18px;align-items:flex-start;background:linear-gradient(145deg,#FFFFFF,#FAF8F5);border:1px solid rgba(243,190,83,.6);border-radius:22px;padding:26px 28px;position:relative;overflow:hidden;box-shadow:0 26px 70px -30px rgba(201,168,76,.45)}
.ab-guar::before{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,transparent,#C9A84C,#F5E6A8,#C9A84C,transparent)}
.ab-guar-ic{flex:0 0 56px;height:56px;border-radius:16px;border:1px solid rgba(243,190,83,.45);background:linear-gradient(145deg,#FFFDF5,#F7EED3);color:#B8923A;display:grid;place-items:center}
.ab-guar-tag{font-size:10.5px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:#A8842F}
.ab-guar h3{font-size:22px;line-height:1.2;margin-top:4px;background-image:linear-gradient(135deg,#B8923A 0%,#C9A84C 35%,#D9BC63 55%,#A8842F 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.ab-guar p{color:var(--muted);font-size:15.5px;line-height:1.6;margin-top:6px}
.ab-guar p b{color:var(--ink)}
@media(max-width:620px){
  .ab-cd-row{gap:6px}.ab-cd-row div{min-width:64px;padding:10px 6px 8px}.ab-cd-row b{font-size:30px}.ab-cd-row em{font-size:22px}
  .ab-offer-card{padding:30px 20px 24px;border-radius:22px}
  .ab-guar{flex-direction:column;align-items:center;text-align:center;padding:24px 20px}
}

.ab-gold{color:#F3BE53;font-weight:inherit}
.ab-hero.ab-wide .lede{max-width:680px}
.ab-banner.ab-plain{display:block;padding:12px 16px}
.ab-trust .ab-cd{margin-top:34px}
.ab-offer-note{position:relative;margin:20px 0 0;font-size:14px;line-height:1.6;color:rgba(255,255,255,.75);border-top:1px solid rgba(255,255,255,.14);padding-top:18px}
.ab-offer-note b{color:#F3BE53}
.ab-offer{padding:44px 0 100px!important}
.ab-cta{text-align:center;margin-top:30px}
.ab-cta .btn{min-width:300px;color:#0C090D!important;text-decoration:none!important}
@media(max-width:620px){.ab-cta .btn{min-width:0;width:100%}}

.ab-faces{text-align:center}
.ab-faces img{display:block;width:100%;max-width:340px;height:auto;margin:0 auto;opacity:.95}
@media(max-width:620px){.ab-faces img{max-width:270px}}
.ab-faces p{margin-top:12px;font-size:15px;font-weight:500;color:var(--ink)}
.ab-faces .ab-stars{margin-top:8px;justify-content:center;gap:2px}
.ab-faces .ab-stars i{background:none;width:auto;height:auto;color:#F3BE53;font-size:20px;line-height:1}

.an-opt .btn{border:0;cursor:pointer;font-family:inherit}
.an-modal[hidden]{display:none!important}
.an-modal{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:flex-start;justify-content:center;padding:4vh 16px;overflow-y:auto}
.an-modal-bg{position:fixed;inset:0;background:rgba(12,9,13,.62);backdrop-filter:blur(6px)}
.an-modal-box{position:relative;width:100%;max-width:880px;background:#EBEAEB;border-radius:28px;padding:34px 26px 18px;box-shadow:0 40px 100px -30px rgba(0,0,0,.6)}
.an-modal-x{position:absolute;top:14px;right:16px;width:40px;height:40px;border-radius:50%;border:1px solid var(--line);background:#fff;font-size:24px;line-height:1;cursor:pointer;color:#0C090D}
.an-modal-head{text-align:center;max-width:560px;margin:0 auto}
.an-modal-head h3{font-size:clamp(26px,3vw,34px);margin-top:4px}
.an-modal-head p{color:var(--muted);font-size:15.5px;line-height:1.6;margin-top:8px}
.an-modal-cal{margin-top:18px;min-height:520px}
.an-modal-cal iframe{width:100%;border:0;min-height:640px;display:block}
.an-modal-ph{border:1.5px dashed #BDB8BB;border-radius:20px;padding:40px 20px;text-align:center;color:var(--muted);background:#fff}
@media(max-width:620px){.an-modal{padding:12px 8px}.an-modal-box{padding:28px 12px 12px;border-radius:22px}}

.ab-offer.ab-offer-first{padding:16px 0 20px!important}
.ab-cta-first{margin-top:28px}
.ab-cd-sec{padding:44px 0 18px!important}
.ab-cd-sec .ab-cd{margin-top:0}
.ab-after-cal{padding:30px 0 10px!important}
.ab-after-cal .ab-guar{margin-top:0}
.ab-trust-last{padding:34px 0 90px!important}

.ab-hero.ab-hero-tight{padding:40px 0 6px!important}
.ab-tl-sec{padding:26px 0 10px!important}
.ab-tl-h{font-size:clamp(26px,3vw,34px)}
.ab-tl.parts{max-width:820px;margin:26px auto 0;gap:12px}
.ab-tl .parts-line{left:22px;top:23px;bottom:23px}
.ab-tl .part{grid-template-columns:46px 1fr;gap:16px}
.ab-tl .part-node{width:46px;height:46px;border-radius:14px;font-size:20px!important}
.ab-tl .part-card{grid-template-columns:160px 1fr;border-radius:18px}
.ab-tl .part-side{padding:16px 18px;display:flex!important;flex-direction:column!important;justify-content:center!important;align-items:flex-start!important;text-align:left!important}
.ab-tl .part-lab{font-size:11px!important;letter-spacing:.14em!important;margin:0!important}
.ab-tl .part-body{padding:14px 22px}
.ab-tl .part-body h3{font-size:18px;margin:0}
.ab-tl .part-body p{font-size:14px;margin-top:3px;line-height:1.5}
.ab-tl-note{max-width:620px;margin:18px auto 0;text-align:center;font-size:13.5px;color:var(--muted)}
.ab-banner.ab-sticky{position:fixed;top:0;left:0;right:0;z-index:99999;margin:0!important;box-shadow:0 10px 30px -18px rgba(0,0,0,.6)}
.ab-sticky-space{height:45px}
@media(max-width:900px){.ab-tl .part-card{grid-template-columns:1fr}.ab-tl .part-side{padding:12px 18px 0!important;border:0!important;text-align:left!important;align-items:flex-start!important}.ab-tl .part-lab{text-align:left!important}.ab-tl .part-body{padding:4px 18px 14px}}
@media(max-width:620px){.ab-tl .part{grid-template-columns:34px 1fr;gap:10px}.ab-tl .part-node{width:34px;height:34px;border-radius:11px;font-size:16px!important}.ab-tl .parts-line{left:16px;top:17px;bottom:17px}.ab-sticky-space{height:64px}}

.ab-tl .part-card{grid-template-columns:1fr!important}
.ab-tl.parts{margin-top:8px}
.ab-hero-tight .ab-lede-short{margin-top:16px;max-width:none}
.ab-hero-tight .ab-lede-short b{color:var(--ink);font-weight:600}

.ab-bl{max-width:760px;margin:10px auto 0;display:flex;flex-direction:column;gap:12px}
.ab-bl-item{display:flex;align-items:center;gap:16px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px 20px;box-shadow:0 16px 40px -32px rgba(12,9,13,.35)}
.ab-bl-ic{flex:0 0 46px;width:46px;height:46px;border-radius:14px;border:1px solid rgba(243,190,83,.45);background:linear-gradient(145deg,#FFFDF5,#F7EED3);color:#B8923A;display:grid;place-items:center}
.ab-bl-item h3{font-size:18px;margin:0}
.ab-bl-item p{font-size:14px;line-height:1.5;color:var(--muted);margin-top:3px}
@media(max-width:620px){.ab-bl-item{padding:12px 14px;gap:12px;align-items:flex-start}.ab-bl-ic{flex-basis:40px;width:40px;height:40px;border-radius:12px}.ab-bl-item h3{font-size:17px}}
/* confirmed */
.ac-video{max-width:860px;margin:30px auto 0}
.ac-video-lab{display:flex;justify-content:center;align-items:center;gap:8px;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;margin-bottom:14px}
.ac-frame{aspect-ratio:16/9;border-radius:24px;background:#0C090D;display:grid;place-items:center;color:#9B9597;font-size:14px;box-shadow:0 40px 80px -40px rgba(0,0,0,.45)}
.ac-frame span{width:68px;height:68px;border-radius:50%;background:#F3BE53;color:#0C090D;display:grid;place-items:center;font-size:22px;padding-left:4px}
.ac-video p{text-align:center;color:var(--muted);font-size:14px;margin-top:12px}
.ac-steps-sec{padding:40px 0 30px!important}
.ac-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;max-width:1000px;margin:0 auto}
.ac-step{background:#fff;border:1px solid var(--line);border-radius:22px;padding:24px 24px 26px;box-shadow:0 20px 50px -36px rgba(12,9,13,.3)}
.ac-step-top{display:flex;justify-content:space-between;align-items:baseline}
.ac-step-top b{font-family:'Barlow',sans-serif!important;font-size:34px;font-weight:700;color:#C9A84C;letter-spacing:-.02em}
.ac-step-top small{font-size:11px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.ac-step h3{font-size:21px;margin-top:12px}
.ac-step p{color:var(--muted);font-size:15px;line-height:1.6;margin-top:8px}
.ac-proof{padding:80px 0!important}
.ac-sub-h{font-size:clamp(24px,2.6vw,30px);text-align:center;margin:56px 0 24px}
.ac-cards{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;max-width:1000px;margin:0 auto}
.ac-card{background:#fff;border:1px solid var(--line);border-radius:22px;overflow:hidden;box-shadow:0 20px 50px -36px rgba(12,9,13,.3)}
.ac-card .ph{aspect-ratio:4/3;overflow:hidden;background:var(--card-2)}
.ac-card .ph img{width:100%;height:100%;object-fit:cover;display:block}
.ac-card .tx{padding:18px 20px 20px}
.ac-card .tx span{font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.ac-card .tx b{display:block;font-family:'Barlow',sans-serif!important;font-size:21px;font-weight:700;line-height:1.2;margin-top:6px}
.ac-table{max-width:1000px;margin:0 auto;width:100%;border-collapse:collapse;font-size:15.5px}
.ac-table th{text-align:left;font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding:0 12px 12px;border-bottom:2px solid var(--ink)}
.ac-table td{padding:16px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.ac-table td:first-child{font-weight:600}
.ac-table td.res{font-family:'Barlow',sans-serif!important;font-weight:700;font-size:19px;white-space:nowrap}
.ac-table td.fld{color:var(--muted)}
.ac-wall{columns:3 280px;column-gap:18px;max-width:1100px;margin:0 auto}
.ac-q{break-inside:avoid;background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px 22px 20px;margin:0 0 18px;box-shadow:0 16px 40px -30px rgba(12,9,13,.25)}
.ac-q.hide{display:none}
.ac-q .who{display:flex;align-items:center;gap:12px}
.ac-q .av{flex:0 0 44px;width:44px;height:44px;border-radius:50%;object-fit:cover;background:var(--card)}
.ac-q .ini{flex:0 0 44px;width:44px;height:44px;border-radius:50%;background:#0C090D;color:#F3BE53;display:grid;place-items:center;font-family:'Barlow',sans-serif!important;font-weight:700;font-size:16px}
.ac-q .nm{font-family:'Barlow',sans-serif!important;font-weight:700;font-size:18px}
.ac-q .st{color:#F3BE53;font-size:13px;letter-spacing:2px;margin-top:2px}
.ac-q .qt{font-family:'Barlow',sans-serif!important;font-weight:700;font-size:19px;line-height:1.25;margin-top:14px}
.ac-q .txt{margin-top:10px;font-size:15px;line-height:1.65;color:#3a3536}
.ac-q .txt p+p{margin-top:10px}
.ac-q.clamp .txt{display:-webkit-box;-webkit-line-clamp:7;-webkit-box-orient:vertical;overflow:hidden}
.ac-q .rm{margin-top:10px;background:none;border:0;padding:0;font:600 14px Poppins,sans-serif;color:var(--ink);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.ac-more{text-align:center;margin-top:8px}
.ac-more button{font:600 16px Poppins,sans-serif;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:999px;padding:14px 26px;cursor:pointer}
.ac-disc{text-align:center;color:var(--muted);font-size:13px;max-width:620px;margin:26px auto 0}
.ac-close{padding:20px 0 100px!important}
.ac-close-card{max-width:680px;margin:0 auto;text-align:center;background:#fff;border:1px solid var(--line);border-radius:28px;padding:40px 34px;box-shadow:0 30px 70px -40px rgba(12,9,13,.35)}
.ac-close-card h2{font-size:clamp(28px,3vw,36px)}
.ac-close-card p{color:var(--muted);font-size:17px;line-height:1.65;margin-top:14px}
.ac-close-card p.strong{color:var(--ink);font-weight:600}
.ac-close-card img{height:58px;width:auto;margin:18px auto 0;display:block}
/* next steps */
.an-opts{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;max-width:1040px;margin:0 auto}
.an-opt{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:22px;padding:26px 24px;box-shadow:0 20px 50px -36px rgba(12,9,13,.3)}
.an-opts.an-two{grid-template-columns:repeat(2,minmax(0,1fr));max-width:760px}
.an-opt.main{border-color:rgba(243,190,83,.7);box-shadow:0 26px 70px -32px rgba(201,168,76,.55)}
.an-opt .tag{align-self:flex-start;font-size:11px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;background:#0C090D;color:#F3BE53;border-radius:999px;padding:5px 11px}
.an-opt h3{font-size:22px;margin-top:16px;line-height:1.2}
.an-opt p{color:var(--muted);font-size:15px;line-height:1.6;margin-top:10px;flex:1}
.an-opt .btn{margin-top:20px;width:100%;padding:15px 22px;font-size:16px;line-height:1.3;color:#0C090D!important;text-decoration:none!important}
.an-opt .btn.ghost{background:#fff!important;border:1.5px solid #0C090D;box-shadow:none}
.an-opt .btn.ghost:hover{background:#0C090D!important;color:#F3BE53!important}
.an-note{max-width:680px;margin:60px auto 0;text-align:center;color:var(--muted);font-size:17px;line-height:1.7}
.an-note img{height:54px;width:auto;margin:16px auto 0;display:block}
@media(max-width:900px){
  .ac-steps,.ac-cards,.an-opts{grid-template-columns:minmax(0,1fr);max-width:520px}
  .ab-hero{padding:40px 0 26px!important}
  .ac-table th:nth-child(2),.ac-table td:nth-child(2){display:none}
  .ac-wall{columns:1}
  .ab-banner{font-size:13px;gap:8px}.ab-banner b{font-size:10.5px;letter-spacing:.1em}
}
"""

def page(title, body, extra_css=''):
    h = head.replace('<title>', '<title>').rstrip()
    h = re.sub(r'<title>.*?</title>', '<title>' + title + '</title>', h, flags=re.S)
    i = h.rindex('</style>')
    h = h[:i] + CSS + extra_css + h[i:]
    return h + '\n</head>\n<body>\n' + body + '\n' + foot + '\n<script></script>\n</body>\n</html>\n'

PH = lambda t: '<span class="ab-ph">' + t + '</span>'
BONUS = PH('[Attendee Bonus]')

# ---------------- /audit-book (masterclass attendees) ----------------
OFFER = [
 ('12 Months Of Access', '10 additional months of Identity Shift&trade; free, 12 months total.'),
 ('Private Kickoff Call With Chris', 'A one-on-one session to set your vision and personalize your approach.'),
 ('Private Graduation Call With Chris', 'A one-on-one session to review your results and map your next steps.'),
 ('2027 Battle Plan Workshop', 'A live workshop to design your vision, goals and execution plan for 2027.'),
 ('Save Up To 20%', 'Exclusive attendee pricing. Savings depend on how you choose to pay.'),
 ('Easy Pay Options', 'Flexible payment options, exclusive to masterclass attendees.'),
]
offer_html = ''.join('<li><i>' + CHECK + '</i><div><b>%s</b><span>%s</span></div></li>' % o for o in OFFER)
CD = '<div class="ab-cd sr"><div class="ab-cd-lab">Your Bonuses Expire In</div><div class="ab-cd-row">' + '<em>:</em>'.join('<div><b data-ocd="%s">00</b><small>%s</small></div>' % x for x in [('d','Days'),('h','Hrs'),('m','Min'),('s','Sec')]) + '</div></div>'

book = '''<div class="ab-banner">Masterclass Attendees Only: <b>Only For The Next 8 People Who Join</b></div>

<section class="hero ab-hero ab-wide">
  <div class="wrap">
    <div class="eyebrow sr">For <span data-mc-date>Tuesday's</span> Masterclass Attendees</div>
    <h1 class="sr">Book Your Identity Audit&trade; And <em>Lock In Your Exclusive Bonuses</em></h1>
    <p class="lede sr"><b>Only for people who attended <span data-mc-date-long>Tuesday's</span> live Masterclass.</b> The next 8 people to book a call and join get 10 extra months of Identity Shift&trade; free, private one-on-one calls with Chris and more. Once the spots are gone, so are the bonuses.</p>
  </div>
  <div id="book"></div>
</section>
<!--CALENDAR-->
<section class="ab-trust">
  <div class="wrap">
    <div class="ab-faces sr"><img src="''' + open('/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad/faces_uri.txt').read() + '''" alt="Identity Shift clients" width="1001" height="98"><p>Trusted By High Achievers Since 2021</p>''' + STAR5 + '''</div>
    ''' + CD + '''
  </div>
</section>
<section class="ab-offer">
  <div class="wrap">
    <div class="ab-offer-card sr">
      <div class="eyebrow">Masterclass Attendees Only</div>
      <h2>Your Exclusive <em>Bonuses</em></h2>
      <ul class="ab-offer-list">''' + offer_html + '''</ul>
      <p class="ab-offer-note"><b>Heads up:</b> these bonuses are only for people who attended this Masterclass. They aren't available on regular calls, and they end when all 8 spots are filled or when the timer runs out, whichever comes first.</p>
    </div>
    <div class="ab-guar sr"><div class="ab-guar-ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div><div><span class="ab-guar-tag">Our Guarantee</span><h3>The &ldquo;Money Where My Mouth Is&rdquo; Guarantee</h3><p>If you qualify, show up to your Identity Audit&trade;, and we decide we can't help you, I'll personally pay you <b>$25 for your time</b>.</p></div></div>
    <div class="ab-cta sr"><a class="btn btn-big" href="#book">Book My Identity Audit&trade;</a></div>
  </div>
</section>
'''

book_alt = '''<div class="ab-banner">Masterclass Attendees Only: <b>Only For The Next 8 People Who Join</b></div>

<section class="hero ab-hero ab-wide">
  <div class="wrap">
    <div class="eyebrow sr">For <span data-mc-date>Tuesday's</span> Masterclass Attendees</div>
    <h1 class="sr">Book Your Identity Audit&trade; And <em>Lock In Your Exclusive Bonuses</em></h1>
    <p class="lede sr"><b>Only for people who attended <span data-mc-date-long>Tuesday's</span> live Masterclass.</b> The next 8 people to book a call and join get 10 extra months of Identity Shift&trade; free, private one-on-one calls with Chris and more. Once the spots are gone, so are the bonuses.</p>
  </div>
</section>
<section class="ab-offer ab-offer-first">
  <div class="wrap">
    <div class="ab-offer-card sr">
      <div class="eyebrow">Masterclass Attendees Only</div>
      <h2>Your Exclusive <em>Bonuses</em></h2>
      <ul class="ab-offer-list">''' + offer_html + '''</ul>
      <p class="ab-offer-note">      <p class="ab-offer-note"><b>Heads up:</b> these bonuses are only for people who attended this Masterclass. They aren't available on regular calls, and they end when all 8 spots are filled or when the timer runs out, whichever comes first.</p>
    </div>
    <div class="ab-cta ab-cta-first sr"><a class="btn btn-big" href="#book">Book My Identity Audit&trade;</a></div>
  </div>
</section>
<section class="ab-trust ab-cd-sec">
  <div class="wrap">
    ''' + CD + '''
  </div>
  <div id="book"></div>
</section>
<!--CALENDAR-->
<section class="ab-offer ab-after-cal">
  <div class="wrap">
    <div class="ab-guar sr"><div class="ab-guar-ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div><div><span class="ab-guar-tag">Our Guarantee</span><h3>The &ldquo;Money Where My Mouth Is&rdquo; Guarantee</h3><p>If you qualify, show up to your Identity Audit&trade;, and we decide we can't help you, I'll personally pay you <b>$25 for your time</b>.</p></div></div>
  </div>
</section>
<section class="ab-trust ab-trust-last">
  <div class="wrap">
    <div class="ab-faces sr"><img src="''' + open('/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad/faces_uri.txt').read() + '''" alt="Identity Shift clients" width="1001" height="98"><p>Trusted By High Achievers Since 2021</p>''' + STAR5 + '''</div>
  </div>
</section>
'''

book_alt2 = '''<div class="ab-banner ab-sticky">Masterclass Attendees Only: <b>Only For The Next 8 People Who Join</b></div>
<div class="ab-sticky-space" aria-hidden="true"></div>

<section class="hero ab-hero ab-hero-tight">
  <div class="wrap">
    <div class="eyebrow sr">For <span data-mc-date>Tuesday's</span> Masterclass Attendees</div>
    <h1 class="sr">Book Your Identity Audit&trade; And <em>Lock In Your Exclusive Bonuses</em></h1>
    <p class="lede sr ab-lede-short"><b>Only for the next 8 people to book a call and join.</b></p>
  </div>
</section>
<section class="learn ab-tl-sec">
  <div class="wrap">
    <div class="ab-bl">
      <div class="ab-bl-item sr"><span class="ab-bl-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M8 14h.01M12 14h.01M16 14h.01M8 18h.01M12 18h.01"/></svg></span><div><h3>12 Months Of Access</h3><p>10 extra months of Identity Shift&trade; free, 12 months total.</p></div></div>
      <div class="ab-bl-item sr"><span class="ab-bl-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M15 10l4.55-2.28A1 1 0 0 1 21 8.62v6.76a1 1 0 0 1-1.45.9L15 14"/><rect x="3" y="6" width="12" height="12" rx="2"/></svg></span><div><h3>Kickoff Call With Chris</h3><p>Map out your first steps and plan one-on-one.</p></div></div>
      <div class="ab-bl-item sr"><span class="ab-bl-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 2 9 2 12 0v-5"/></svg></span><div><h3>Graduation Call With Chris</h3><p>Review your results and map your next steps, one-on-one.</p></div></div>
      <div class="ab-bl-item sr"><span class="ab-bl-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/></svg></span><div><h3>2027 Battle Plan Workshop</h3><p>Create your personalized playbook for winning the year in 2027.</p></div></div>
      <div class="ab-bl-item sr"><span class="ab-bl-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20.59 13.41 13.42 20.58a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><path d="M7 7h.01"/></svg></span><div><h3>Save Up To 20%</h3><p>Exclusive attendee pricing. Savings depend on how you choose to pay.</p></div></div>
      <div class="ab-bl-item sr"><span class="ab-bl-ic"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20M6 15h4"/></svg></span><div><h3>Easy Pay Options</h3><p>Flexible payment options, exclusive to masterclass attendees.</p></div></div>
    </div>
    <div class="ab-cta ab-cta-first sr"><a class="btn btn-big" href="#book">Book My Identity Audit&trade;</a></div>
  </div>
</section>
<section class="ab-trust ab-cd-sec">
  <div class="wrap">
    ''' + CD + '''
  </div>
  <div id="book"></div>
</section>
<!--CALENDAR-->
<section class="ab-offer ab-after-cal">
  <div class="wrap">
    <div class="ab-guar sr"><div class="ab-guar-ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div><div><span class="ab-guar-tag">Our Guarantee</span><h3>The &ldquo;Money Where My Mouth Is&rdquo; Guarantee</h3><p>If you qualify, show up to your Identity Audit&trade;, and we decide we can't help you, I'll personally pay you <b>$25 for your time</b>.</p></div></div>
  </div>
</section>
<section class="ab-trust ab-trust-last">
  <div class="wrap">
    <div class="ab-faces sr"><img src="''' + open('/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad/faces_uri.txt').read() + '''" alt="Identity Shift clients" width="1001" height="98"><p>Trusted By High Achievers Since 2021</p>''' + STAR5 + '''</div>
  </div>
</section>
'''

# ---------------- /audit-confirmed ----------------
P = {
 'brett': ('https://files.leadconnectorhq.com/file/6a24158cfc95b2454998ee86/brett-henry.png', 'Brett', '$60K &rarr; $100K+/Month', '50% 40%'),
 'bj': ('https://files.leadconnectorhq.com/file/6b11b626ab9c968c9ca815dd/bj-bucchino-photo.jpg', 'BJ', '$1.5M+ In Deals Closed In 10 Days', '50% 45%;transform:scale(1.75)'),
 'dylan': ('https://files.leadconnectorhq.com/file/6b11b671927691569c59cedd/dylan-legendre-photo.jpg', 'Dylan', '$10K &rarr; $40K In A Month', '50% 30%'),
}
cards = ''.join('<div class="ac-card sr"><div class="ph"><img src="%s" alt="%s" loading="lazy" style="object-position:%s"></div><div class="tx"><span>Client Result &middot; %s</span><b>%s</b></div></div>' % (u, n, pos, n, r) for u, n, r, pos in P.values())
rows = [('Brett Henry', 'Business Owner', '$60K &rarr; $120K+/Mo'), ('BJ Bucchino', 'Sales Professional', '$1.5M+ In 10 Days'),
        ('Dylan Legendre', 'Mobile Home Loans', '$10K &rarr; $40K/Mo'), ('Aaron Saunders', 'Sales', '$8K/Mo In Commissions')]
table = '<table class="ac-table sr"><thead><tr><th>Name</th><th>Work</th><th>Result</th></tr></thead><tbody>' + ''.join('<tr><td>%s</td><td class="fld">%s</td><td class="res">%s</td></tr>' % r for r in rows) + '</tbody></table>'

WALL = json.load(open('/home/user/websites/wall/wall.json'))
SKIP = {'Jared', 'Thea Karlsson', 'Melissa Jones', 'Chad Renslow', 'Chad Heffelfinger', 'Cally Carroll', 'Tone', 'Henrike'}
ORDER = ['Brett Henry', 'BJ Bucchino', 'Dylan Legendre', 'Kyle Smart', 'Grant Keaton', 'Aaron Saunders', 'Jacob Tomsich', 'Lyss Miller', 'Spencer Cutler']
items = [t for t in WALL if t['name'] not in SKIP]
items.sort(key=lambda t: ORDER.index(t['name']) if t['name'] in ORDER else 99)
def q(t, i):
    body = t['body'] if isinstance(t['body'], list) else [t['body']]
    av = '<img class="av" src="%s" alt="">' % t['img'] if t.get('img') else '<span class="ini">%s</span>' % H.escape(t['name'][:1])
    qt = '<div class="qt">%s</div>' % H.escape(t['title']) if t.get('title') else ''
    return '<div class="ac-q clamp%s"><div class="who">%s<div><div class="nm">%s</div><div class="st">&#9733;&#9733;&#9733;&#9733;&#9733;</div></div></div>%s<div class="txt">%s</div></div>' % (
        ' hide' if i >= 9 else '', av, H.escape(t['name']), qt, ''.join('<p>%s</p>' % H.escape(p) for p in body if p.strip()))
wall = '<div class="ac-wall" id="ac-wall">' + ''.join(q(t, i) for i, t in enumerate(items)) + '</div>' + ('<div class="ac-more"><button type="button" id="ac-more">Show All Testimonials</button></div>' if len(items) > 9 else '')

conf = '''<style>/* VIDEO HIDDEN FOR LAUNCH: delete this line to bring the video back */ .ac-video{display:none!important}</style>
<div class="ab-banner ab-plain">Your <span class="ab-gold">Exclusive Attendee Offer</span> Is Reserved For Your Call</div>

<section class="hero ab-hero">
  <div class="wrap">
    <div class="eyebrow sr">Your Call Is Tentatively Booked</div>
    <h1 class="sr">3 Quick Steps To <em>Confirm</em> Your Call</h1>
    <p class="lede sr">Complete these before we meet. It takes less than 5 minutes, and it makes sure we can use our time together well.</p>
    <!-- ===== VIDEO: swap this frame for your video embed ===== -->
    <div class="ac-video sr"><div class="ac-video-lab">&#9654;&nbsp; Watch This 3-Minute Video First</div><div class="ac-frame" role="img" aria-label="Video placeholder"><span>&#9654;</span></div><p>Headphones in and sound up for the best experience.</p></div>
  </div>
</section>

<section class="ac-steps-sec">
  <div class="wrap">
    <div class="ac-steps">
      <div class="ac-step sr"><div class="ac-step-top"><b>01</b><small>Your Email</small></div><h3>Add It To Your Calendar</h3><p>Your confirmation email has the call time and an add-to-calendar link. Save it now so nothing gets in the way.</p></div>
      <div class="ac-step sr"><div class="ac-step-top"><b>02</b><small>Your Phone</small></div><h3>Confirm By Text</h3><p>We'll text you within 10 minutes. Reply YES to confirm your call. Unconfirmed calls may be released.</p></div>
      <div class="ac-step sr"><div class="ac-step-top"><b>03</b><small>Below</small></div><h3>Do Your Research On Us</h3><p>See the results and read what clients say. Scroll down, it's all right here.</p></div>
    </div>
  </div>
</section>

<section class="ac-proof">
  <div class="wrap">
    <div class="eyebrow sr">Step 3 &middot; Do Your Research</div>
    <h2 class="sr">Don't Take My Word For It. <em>See The Results.</em></h2>
    <p class="sec-sub sr">Look through the results and read the reviews before our call. You'll show up knowing exactly who you're talking to.</p>
    <h3 class="ac-sub-h sr">Client Results</h3>
    <div class="ac-cards">''' + cards + '''</div>
    <h3 class="ac-sub-h sr">Real People. <em>Real Results.</em></h3>
    ''' + table + '''
    <h3 class="ac-sub-h sr">What Clients Say</h3>
    ''' + wall + '''
    <p class="ac-disc">The results shown are not typical. Individual outcomes are not guaranteed and depend on your effort, experience and circumstances.</p>
  </div>
</section>

<section class="ac-close">
  <div class="wrap">
    <div class="ac-close-card sr">
      <h2>We'll See You On The Call</h2>
      <p>You'll meet on Zoom at your selected time with one of our advisors. Please show up on time, in a quiet room, with no distractions. We promise to do the same.</p>
      <p class="strong">Your exclusive masterclass attendee offer is held for this call only.</p>
      <p>Talk soon,</p>
      <img src="assets/signature.png" alt="Chris Conder">
    </div>
  </div>
</section>
'''

# ---------------- /audit-next-steps ----------------
nexts = '''<section class="hero ab-hero">
  <div class="wrap">
    <div class="eyebrow sr">Thanks For Applying</div>
    <h1 class="sr">Here's Your Best <em>Next Step.</em></h1>
    <p class="lede sr">Based on your answers, an Identity Audit&trade; isn't the right fit right now. That's not a no forever. It just means there's a better place to start, and here it is.</p>
  </div>
</section>

<section class="ac-steps-sec" style="padding-bottom:100px!important">
  <div class="wrap">
    <div class="an-opts an-two">
      <div class="an-opt main sr"><span class="tag">Recommended</span><h3>Talk It Through With My Team</h3><p>A short Identity Shift&trade; Consult to look at where you are and the right next step for you. No pressure, no pitch.</p><button type="button" class="btn" data-consult-open>Book A Quick Consult</button></div>
      <div class="an-opt sr"><span class="tag">$17</span><h3>Start The 3-Day Identity Shift&trade; Challenge</h3><p>A step-by-step mini course and private community to start shifting your identity this week.</p><a class="btn ghost" href="https://skool.com/identity-shifting" target="_blank" rel="noopener">Start The Challenge</a></div>
    </div>
    <div class="an-modal" id="an-consult" hidden aria-hidden="true">
      <div class="an-modal-bg" data-consult-close></div>
      <div class="an-modal-box" role="dialog" aria-modal="true" aria-label="Book a quick consult">
        <button type="button" class="an-modal-x" data-consult-close aria-label="Close">&times;</button>
        <div class="an-modal-head"><div class="eyebrow">Identity Shift&trade; Consult</div><h3>Book A <em>Quick Consult</em></h3><p>Pick a time that works for you. We'll look at where you are and the right next step. No pressure, no pitch.</p></div>
        <div class="an-modal-cal" data-consult-cal></div>
      </div>
    </div>
    <div class="an-note sr">Wherever you start, you're in the right place. When the timing is right, I'd love to work with you.<img src="assets/signature.png" alt="Chris Conder"></div>
  </div>
</section>
'''

nexts_general = '''<section class="hero ab-hero">
  <div class="wrap">
    <div class="eyebrow sr">Thanks For Applying</div>
    <h1 class="sr">Here's Your Best <em>Next Step.</em></h1>
    <p class="lede sr">Based on your answers, an Identity Audit&trade; isn't the right fit right now. That's not a no forever. It just means there's a better place to start, and here it is.</p>
  </div>
</section>

<section class="ac-steps-sec" style="padding-bottom:100px!important">
  <div class="wrap">
    <div class="an-opts">
      <div class="an-opt main sr"><span class="tag">Recommended</span><h3>Talk It Through With My Team</h3><p>A short Identity Shift&trade; Consult to look at where you are and the right next step for you. No pressure, no pitch.</p><button type="button" class="btn" data-consult-open>Book A Quick Consult</button></div>
      <div class="an-opt sr"><span class="tag">$17</span><h3>Start The 3-Day Identity Shift&trade; Challenge</h3><p>A step-by-step mini course and private community to start shifting your identity this week.</p><a class="btn ghost" href="https://skool.com/identity-shifting" target="_blank" rel="noopener">Start The Challenge</a></div>
      <div class="an-opt sr"><span class="tag">Free</span><h3>Join The Next Live Masterclass</h3><p>Discover what's keeping you stuck and how identity shifting helps you break through. Live every week.</p><a class="btn ghost" href="https://chrisconder.com/masterclass">Save My Free Seat</a></div>
    </div>
    <div class="an-modal" id="an-consult" hidden aria-hidden="true">
      <div class="an-modal-bg" data-consult-close></div>
      <div class="an-modal-box" role="dialog" aria-modal="true" aria-label="Book a quick consult">
        <button type="button" class="an-modal-x" data-consult-close aria-label="Close">&times;</button>
        <div class="an-modal-head"><div class="eyebrow">Identity Shift&trade; Consult</div><h3>Book A <em>Quick Consult</em></h3><p>Pick a time that works for you. We'll look at where you are and the right next step. No pressure, no pitch.</p></div>
        <div class="an-modal-cal" data-consult-cal></div>
      </div>
    </div>
    <div class="an-note sr">Wherever you start, you're in the right place. When the timing is right, I'd love to work with you.<img src="assets/signature.png" alt="Chris Conder"></div>
  </div>
</section>
'''

for fn, title, body in [('audit-book.html', 'Book Your Identity Audit', book), ('audit-confirmed.html', 'Your Call Is Booked', conf), ('audit-next-steps.html', 'Your Next Step', nexts), ('audit-next-steps-general.html', 'Your Next Step', nexts_general), ('audit-book-alt.html', 'Book Your Identity Audit', book_alt), ('audit-book-alt2.html', 'Book Your Identity Audit', book_alt2)]:
    open(SRC + fn, 'w').write(page(title, body))
    print(fn, len(page(title, body)) // 1024, 'KB')
