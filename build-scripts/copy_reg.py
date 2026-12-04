import re
P = '/home/user/site-src/registration.html'
s = open(P).read()

def R(pat, rep, count=1):
    global s
    assert re.search(pat, s, re.S), 'no match: ' + pat[:90]
    s = re.sub(pat, lambda m: rep(m) if callable(rep) else rep, s, count=count, flags=re.S)

# ---- hero
R(r'<div class="pill sr"><span>Free</span><b>Identity Shift™ Masterclass</b></div>',
  '<div class="pill eyebrow-pill sr"><b>Free Live Masterclass for Entrepreneurs &amp; Sales Professionals</b></div>')
R(r'<h1 class="sr">Find The Identity.*?</h1>', '<h1 class="sr">Stop Getting <em>in Your Own Way</em></h1>')
R(r'<p class="lede sr">A 75-minute live training on why.*?</p>',
  '<p class="lede sr">Discover why you keep procrastinating, second-guessing, and holding yourself back, even when you know you\'re capable of more.</p>\n      <p class="lede lede-strong sr">And how identity shifting can help you perform at a higher level, make more money, and have a greater impact.</p>')
R(r'75 min on Zoom', '75 Minutes on Zoom', count=0)
R(r'<small>Limited spots available</small>', '<small>100% Free &bull; Live Training + Q&amp;A</small>')

# ---- what you'll learn
R(r'<h2 class="sr">What You\'ll Learn <em>In 75 Minutes</em></h2>\s*<p class="sec-sub sr">.*?</p>',
  '<h2 class="sr">What You\'ll <em>Learn</em></h2>')
parts = [
    ('Part 1', "Why You Keep Getting in Your Own Way",
     "Discover why more information, motivation, and discipline haven't stopped your self-sabotage, and why your identity may be the missing piece."),
    ('Part 2', "How to Become the Person Your Next Level Requires",
     "Discover how to start shifting your self-image and beliefs so you can stop holding yourself back and start following through."),
    ('Part 3', "How to Make the Shift Without Overhauling Your Life",
     "Learn how to begin applying identity shifting even if you're busy, you've tried everything, or you've struggled to make lasting changes."),
]
for lab, h, p in parts:
    R(r'<div class="part-side"><div class="part-lab">' + lab + r'</div><div class="part-time">.*?</div></div>\s*<div class="part-body">.*?<div class="leave">.*?</div></div>',
      '<div class="part-side"><div class="part-lab">' + lab + '</div></div>\n          <div class="part-body"><h3>' + h + '</h3><p>' + p + '</p></div>')
R(r'<h3>Show Up Live, Get The Identity Worksheet</h3><p>.*?</p>',
  '<h3>Identity Shift™ Meditation</h3><p>Attend live and get the daily mental reprogramming audio our clients use to break through.</p>')
R(r'<span class="bonus-chip">Live attendees only</span>', '<span class="bonus-chip">Free live bonus</span>')

# ---- proof: three real results, the other three slots removed
proofs = [('Brett', '$60K → $100K+/Month', 'Business revenue growth reported by a coaching client.'),
          ('Dylan', 'From Inconsistent Production to Record Months', 'Sales performance improvement reported by a coaching client.'),
          ('Aaron', 'From Procrastination &amp; Self-Doubt to $8K/Month in Commissions', 'Sales commissions reported by a coaching client.')]
for i, (name, head, sub) in enumerate(proofs, 1):
    R(r'<div class="pf-shot">Client result screenshot ' + str(i) + r'</div><div class="pf-txt">.*?</p></div>',
      '<div class="pf-shot">' + name + '\'s result screenshot</div><div class="pf-txt"><span class="pf-lab">Client result &middot; ' + name + '</span><b>' + head + '</b><p>' + sub + '</p></div>')
for i in (4, 5, 6):
    R(r'<section class="proof-one"><div class="wrap"><div class="pf sr"><div class="pf-shot">Client result screenshot ' + str(i) + r'</div>.*?</section>\s*', '')

# ---- seat cards
CHK = re.search(r'<li><i>(<svg.*?</svg>)</i>', s, re.S).group(1)
items = ['The 75-minute live masterclass', 'Practical exercises + live Q&amp;A', 'Identity Shift™ Meditation (attend live)']
newlist = '<ul>' + ''.join('<li><i>' + CHK + '</i>' + t + '</li>' for t in items) + '</ul>'
R(r'(<section class="seat-sec" id="register">.*?<div class="seat-lab">This is what you get:</div>)<ul>.*?</ul>',
  lambda m: m.group(1) + newlist)
R(r'(<section class="seat-sec last" id="register-2">.*?)<h2>Secure Your Seat</h2>',
  lambda m: m.group(1) + '<h2>Ready to Stop Getting <em>in Your Own Way?</em></h2>\n        <p class="seat-sub">Join me live and discover how identity shifting could help you break through what\'s holding you back.</p>')
R(r'(<section class="seat-sec last" id="register-2">.*?)<div class="seat-box">.*?</ul></div>\s*', lambda m: m.group(1))

# ---- who it's for
R(r'<h2 class="sr">Is This Training <em>For You\?</em></h2>', '<h2 class="sr">Is This Training <em>for You?</em></h2>')
yes = ["You're an entrepreneur, business owner, or sales professional who knows you're capable of more.",
       "You procrastinate, second-guess yourself, or struggle to consistently follow through.",
       "You've invested in books, courses, or coaching but still find yourself getting in your own way.",
       "You're ready to work on yourself so you can perform better and create better results."]
no = ["You're looking for another business tactic or quick productivity hack.",
      "You want results without changing how you think or act.",
      "You're not willing to participate and implement what you learn."]
R(r'(<div class="ba-card yes sr"><h3>This Is For You If&hellip;</h3>)<ul>.*?</ul>', lambda m: m.group(1) + '<ul>' + ''.join('<li>' + t + '</li>' for t in yes) + '</ul>')
R(r'(<div class="ba-card no sr"><h3>This Isn\'t For You If&hellip;</h3>)<ul>.*?</ul>', lambda m: m.group(1) + '<ul>' + ''.join('<li>' + t + '</li>' for t in no) + '</ul>')

# ---- host bio
bio = ["At 18, I was struggling with self-sabotage, insecurity, drug charges, and the pressure of needing $10,000 in less than 30 days.",
       "Discovering identity shifting became a turning point in my life.",
       "Fast forward to now I’ve collected over $1 million in cash, sold over $30 million in products and services, grown an audience of over 100,000 people, and transformed how I showed up in my life and business.",
       "Now I help entrepreneurs and professionals shift their identities so they can perform better, make more money, and have a greater impact."]
R(r'(<div class="host-role sr">Founder, Identity Shift™</div>)<p class="sr">At 18 I was facing.*?</p>',
  lambda m: m.group(1) + ''.join('<p class="sr bio">' + t + '</p>' for t in bio))

# ---- event details
R(r'<h2 class="sr">Everything <em>You Need To Know</em></h2>', '<h2 class="sr">Everything You Need <em>to Know</em></h2>')
R(r'(<h3>What</h3>)<p>.*?</p>', lambda m: m.group(1) + '<p>A free 75-minute live Identity Shift™ Masterclass, including practical exercises and Q&amp;A.</p>')
R(r'(<h3>When</h3>)<p>.*?</p>', lambda m: m.group(1) + '<p>Tuesday at 7:00 PM CT.</p>')
R(r'(<h3>Where</h3>)<p>.*?</p>', lambda m: m.group(1) + '<p>Live on Zoom. Your access link will be sent after registration.</p>')

# ---- FAQ
faq = [("Is the masterclass really free?", "Yes. Registration is completely free."),
       ("Do I need to know anything about identity shifting?", "No. I'll explain the concepts and guide you through how to begin applying them."),
       ("Do I need to prepare anything?", "Bring something to write with and be ready to participate."),
       ("Will there be a replay?", "The free registration is for the live event. Replay access is included in the optional Identity Shift™ Challenge."),
       ("Will there be an offer?", "Yes. I'll share an optional opportunity to get additional help implementing what you learn."),
       ("What if I can't attend live?", "You can explore replay access through the optional challenge upgrade.")]
R(r'(<div class="faq-list sr">).*?(</div>\s*</div>\s*</section>)',
  lambda m: m.group(1) + '\n' + ''.join('      <details><summary>' + q + '</summary><p>' + a + '</p></details>\n' for q, a in faq) + '    ' + m.group(2))

# ---- styles for the new pieces
css = """
/* copy round: hero eyebrow pill, second lede line, multi-paragraph bio */
.eyebrow-pill{padding:8px 18px!important;max-width:100%}
.eyebrow-pill b{background:none!important;color:var(--acc)!important;padding:0!important;font-size:11.5px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;line-height:1.45;text-align:center}
.lede-strong{color:var(--ink)!important;font-weight:600;margin-top:12px!important}
.host p.bio{margin-top:12px}
.host p.bio:first-of-type{margin-top:18px}
@media(max-width:620px){.eyebrow-pill{padding:8px 14px!important}.eyebrow-pill b{font-size:10.5px;letter-spacing:.1em}}
"""
i = s.rindex('</style>', 0, s.index('</head>'))
s = s[:i] + css + s[i:]
open(P, 'w').write(s)
print('registration ok')
