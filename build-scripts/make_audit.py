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
book = '''<div class="ab-banner">Masterclass Attendees Only: <b>''' + BONUS + ''' For The Next ''' + PH('[#]') + ''' People Who Book</b></div>

<section class="hero ab-hero">
  <div class="wrap">
    <div class="eyebrow sr">For <span data-mc-date>Tuesday's</span> Masterclass Attendees</div>
    <h1 class="sr">Book Your Identity Audit And <em>Lock In Your Bonus</em></h1>
    <p class="lede sr"><b>Only for people who attended <span data-mc-date-long>Tuesday's</span> live Masterclass.</b> The next ''' + PH('[#]') + ''' people to book get ''' + BONUS + '''. Once the spots are gone, so is the bonus.</p>
  </div>
</section>
<!--CALENDAR-->
<section class="ab-trust">
  <div class="wrap">
    <div class="ab-rating sr"><b>Excellent</b>''' + STAR5 + '''27 Five-Star Client Reviews</div>
    <div class="ab-pills sr"><span>$60K &rarr; $100K+/Mo Client</span><span>$1.5M+ Closed In 10 Days</span><span>Founder, Identity Shift&trade;</span></div>
  </div>
</section>
<section class="ab-heads">
  <div class="wrap">
    <div class="ab-note sr">''' + ALERT + '''<div><b>Heads up:</b> this bonus is only for people who attended this Masterclass. It isn't offered on regular calls, and once the ''' + PH('[#]') + ''' spots are taken, it's gone.</div></div>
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

conf = '''<div class="ab-banner">Your <b>''' + BONUS + '''</b> Is Reserved For Your Call</div>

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
      <h2>See You On The Call</h2>
      <p>We'll meet on Zoom at your selected time. Please show up on time, in a quiet room, with no distractions. I promise to do the same.</p>
      <p class="strong">Your ''' + BONUS + ''' is held for this call only.</p>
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
    <p class="lede sr">Based on your answers, an Identity Audit isn't the right fit right now. That's not a no forever. It just means there's a better place to start, and here it is.</p>
  </div>
</section>

<section class="ac-steps-sec" style="padding-bottom:100px!important">
  <div class="wrap">
    <div class="an-opts">
      <div class="an-opt main sr"><span class="tag">Recommended</span><h3>Talk It Through With My Team</h3><p>A short ''' + PH('[Call Name]') + ''' to look at where you are and the right next step for you. No pressure, no pitch.</p><a class="btn" href="/consult-book">Book A ''' + PH('[Call Name]') + '''</a></div>
      <div class="an-opt sr"><span class="tag">$17</span><h3>Start The 3-Day Identity Shift&trade; Challenge</h3><p>A step-by-step mini course and private community to start shifting your identity this week.</p><a class="btn ghost" href="/masterclass-upgrade">Start The Challenge</a></div>
      <div class="an-opt sr"><span class="tag">Free</span><h3>Join The Next Live Masterclass</h3><p>Discover what's keeping you stuck and how identity shifting helps you break through. Live every week.</p><a class="btn ghost" href="/masterclass">Save My Free Seat</a></div>
    </div>
    <div class="an-note sr">Wherever you start, you're in the right place. When the timing is right, I'd love to work with you.<img src="assets/signature.png" alt="Chris Conder"></div>
  </div>
</section>
'''

for fn, title, body in [('audit-book.html', 'Book Your Identity Audit', book), ('audit-confirmed.html', 'Your Call Is Booked', conf), ('audit-next-steps.html', 'Your Next Step', nexts)]:
    open(SRC + fn, 'w').write(page(title, body))
    print(fn, len(page(title, body)) // 1024, 'KB')
