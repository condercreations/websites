import re
P = '/home/user/site-src/orderbump.html'
s = open(P).read()

def R(pat, rep, count=1):
    global s
    assert re.search(pat, s, re.S), 'no match: ' + pat[:90]
    s = re.sub(pat, lambda m: rep(m) if callable(rep) else rep, s, count=count, flags=re.S)

# ---- hero
R(r'(<div class="saved sr"><svg.*?</svg>) Your seat is saved</div>', lambda m: m.group(1) + ' Your free masterclass seat is reserved</div>')
R(r'<h1 class="sr">Wait! Before The Masterclass.*?</h1>', '<h1 class="sr">Don\'t Just Learn About Identity Shifting. <em>Start Making the Shift.</em></h1>')
R(r'<p class="lede sr">Keep the shift going.*?</p>',
  '<p class="lede sr">Add the <b>3-Day Identity Shift™ Challenge</b> and turn what you learn in the masterclass into real action.</p>\n      <p class="lede sr">For just <b>$17</b>, get a step-by-step mini course, private community, and full masterclass replay.</p>')
R(r'<span>one-time payment</span>', '<span>One-Time Payment</span>', count=0)
R(r'<a class="btn btn-big" href="#order">Yes, Add The Challenge</a><a class="nothanks" href="#">No thanks, take me to my confirmation</a>',
  '<a class="btn btn-big" href="#order">Yes! Add the Challenge</a><a class="nothanks" href="#">No thanks, take me to my confirmation.</a>')
R(r'<b>Find the identity</b>', '<b>Identify your identity</b>')
R(r'<b>Write the new one</b>', '<b>Define your next level</b>')
R(r'<b>Act as that person</b>', '<b>Install the playbook</b>')

# ---- everything inside
R(r'<h2 class="sr">Everything In <em>The Challenge</em></h2>\s*<p class="sec-sub sr">.*?</p>', '<h2 class="sr">Everything Inside <em>the Challenge</em></h2>')
items = [
  (r'<div class="part-lab">Instant access</div><div class="part-time">3 short lessons</div></div>\s*<div class="part-body">.*?</ul></div>',
   '<div class="part-lab">Instant access</div></div>\n        <div class="part-body"><h3>The 3-Day Identity Shift™ Mini Course</h3><p>Go beyond understanding identity shifting and start putting it into practice.</p>\n          <ul><li><b>Day 1:</b> Identify the identity that\'s holding you back.</li><li><b>Day 2:</b> Define the identity your next level requires.</li><li><b>Day 3:</b> Install the proven playbook to make the shift.</li></ul></div>'),
  (r'<div class="part-lab">Instant access</div><div class="part-time">Community</div></div>\s*<div class="part-body">.*?</ul></div>',
   '<div class="part-lab">Instant access</div></div>\n        <div class="part-body"><h3>Private Identity Shift™ Community</h3><p>Get support, share your progress, and stay accountable alongside people committed to making a change.</p></div>'),
  (r'<div class="part-lab">After the masterclass</div><div class="part-time">Full recording</div></div>\s*<div class="part-body">.*?</ul></div>',
   '<div class="part-lab">After the masterclass</div></div>\n        <div class="part-body"><h3>Full Masterclass Replay</h3><p>Rewatch the complete training so you can revisit the lessons and implement them at your own pace.</p></div>'),
  (r'<div class="part slot sr"><div class="part-node">4</div><div class="part-card">\s*<div class="part-side">.*?</div></div></div>',
   '<div class="part sr"><div class="part-node">4</div><div class="part-card">\n        <div class="part-side"><div class="part-lab">Bonus</div><div class="part-time">$1,000 value</div></div>\n        <div class="part-body"><h3>The Reality Design Masterclass</h3><p>Chris\'s previous program, included as a bonus.</p></div></div></div>'),
  (r'<div class="part slot sr"><div class="part-node">5</div><div class="part-card">\s*<div class="part-side">.*?</div></div></div>',
   '<div class="part sr"><div class="part-node">5</div><div class="part-card">\n        <div class="part-side"><div class="part-lab">Bonus</div></div>\n        <div class="part-body"><h3>Money Magnet Meditations</h3><p>Designed to remove subconscious blocks and increase your income.</p></div></div></div>'),
]
for pat, rep in items: R(pat, rep)

# ---- no placeholder proof card on this page (no result was supplied for it)
R(r'<section class="proof-one">.*?</section>\s*', '')

# ---- order card
R(r'<h2>Add The <em>3-Day Challenge</em></h2>',
  '<h2>Start Making the Shift <em>for $17</em></h2>\n    <p class="seat-sub">Everything you need to begin applying identity shifting instead of simply learning about it.</p>')
CHK = re.search(r'<li><i>(<svg.*?</svg>)</i>', s, re.S).group(1)
gets = ['The 3-Day Identity Shift™ Mini Course', 'Private Identity Shift™ Community', 'Full Masterclass Replay',
        'Bonus: The Reality Design Masterclass ($1,000 value)', 'Bonus: Money Magnet Meditations']
R(r'(<div class="seat-lab">You get:</div>)<ul>.*?</ul>', lambda m: m.group(1) + '<ul>\n      ' + ''.join('<li><i>' + CHK + '</i>' + t + '</li>' for t in gets) + '</ul>')
R(r'Complete My Order &middot; \$17', 'Yes! Add the Challenge')
R(r'<a class="nothanks light" href="#">No thanks, take me to my confirmation</a>',
  '<p class="onote">One-time payment. No subscription.</p>\n    <a class="nothanks light" href="#"><b>No thanks, take me to my confirmation.</b></a>')

# ---- FAQ kept, matched to the new copy
R(r'<p>Yes\. \$17 once, nothing renews\.</p>', '<p>Yes. One-time payment. No subscription.</p>')

css = """
/* copy round */
.bump-hero h1{font-size:clamp(34px,4.4vw,54px)!important}
.bump-hero .lede + .lede{margin-top:10px}
.bump-hero .lede b{color:var(--ink);font-weight:600}
.part-body li b{font-weight:600;color:var(--ink)}
.onote{margin-top:14px;font-size:13.5px;color:#E9E6E6}
"""
i = s.rindex('</style>', 0, s.index('</head>'))
s = s[:i] + css + s[i:]
open(P, 'w').write(s)
print('order bump ok')
