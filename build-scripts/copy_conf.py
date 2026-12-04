import re
BASE = open('/home/user/site-src/confirmation-before-copy.html').read()

def make(v):
    s = BASE
    def R(pat, rep, count=1):
        nonlocal s
        assert re.search(pat, s, re.S), v + ' no match: ' + pat[:90]
        s = re.sub(pat, lambda m: rep(m) if callable(rep) else rep, s, count=count, flags=re.S)
    paid = v == 'paid'
    # hero
    R(r'(<div class="saved sr"><svg.*?</svg>) You\'re registered</div>', lambda m: m.group(1) + (" You're all set!" if paid else " You're registered!") + '</div>')
    R(r'<h1 class="sr">You\'re In! <em>See You Live</em></h1>', '<h1 class="sr">You\'re In! <em>See You Live.</em></h1>')
    lede = ('<p class="lede sr">Your masterclass seat is reserved, and your <b>3-Day Identity Shift™ Challenge</b> is ready.</p>\n    <p class="lede sr">Watch this quick message from Chris, add the masterclass to your calendar, and get started with Day 1.</p>'
            if paid else
            '<p class="lede sr">Your seat for <b>Stop Getting in Your Own Way</b> is reserved.</p>\n    <p class="lede sr">Watch this quick message from Chris, then add the masterclass to your calendar.</p>')
    R(r'<p class="lede sr">Watch this short video.*?</p>', lede)
    R(r'(<div class="meta sr"><span><svg.*?</svg>)<span data-date="long"></span>', lambda m: m.group(1) + '<span data-when="day"></span>')
    R(r'75 min on Zoom', '75 Minutes on Zoom')
    R(r'<p class="zline sr">.*?</p>', '' if paid else '<p class="zline sr">Your Zoom link will arrive by email.</p>')
    # calendar card
    R(r'<h2>Add It To <em>Your Calendar</em></h2>', '<h2>Add It to <em>Your Calendar</em></h2>' +
      ('' if paid else '\n    <p class="seat-sub">Don\'t let another commitment get in the way of your breakthrough.</p>'))
    R(r'download="identity-shift-masterclass.ics">Apple</a>', 'download="identity-shift-masterclass.ics">Apple Calendar</a>')
    # three steps
    R(r'<h2 class="sr">Three Quick <em>Steps</em></h2>\s*<p class="sec-sub sr">.*?</p>',
      '<h2 class="sr">Three Quick <em>Steps</em></h2>' if paid else '<h2 class="sr">Three Quick Steps <em>Before the Masterclass</em></h2>')
    steps = ([("Save the Masterclass Date", "Block off the time so you can join live."),
              ("Check Your Email", "Your Zoom details and private community invitation are on their way."),
              ("Start Your Identity Shift™ Challenge", "Join the private group and begin the first lesson.")]
             if paid else
             [("Save the Date", "Block off 75 minutes so you can fully participate."),
              ("Watch for Your Zoom Link", "Check your inbox for the confirmation email and keep the link somewhere accessible."),
              ("Come Ready to Do the Work", "Bring something to write with, find a quiet place, and be ready to participate in the exercises.")])
    R(r'(<div class="part-lab">Right now</div>)<div class="part-time">.*?</div>(</div>\s*<div class="part-body">)<h3>.*?</h3><p>.*?</p>',
      lambda m: m.group(1) + m.group(2) + '<h3>' + steps[0][0] + '</h3><p>' + steps[0][1] + '</p>')
    R(r'(<div class="part-lab">Today</div>)<div class="part-time">.*?</div>(</div>\s*<div class="part-body">).*?</ul></div>',
      lambda m: m.group(1) + m.group(2) + '<h3>' + steps[1][0] + '</h3><p>' + steps[1][1] + '</p></div>')
    R(r'(<div class="part-lab">Before you join</div>)<div class="part-time">.*?</div>(</div>\s*<div class="part-body">).*?</ul></div>',
      lambda m: m.group(1) + m.group(2) + '<h3>' + steps[2][0] + '</h3><p>' + steps[2][1] + '</p></div>')
    # challenge access (paid only)
    if paid:
        R(r'<p class="sec-sub sr">Everything lives inside.*?</p>', '<p class="sec-sub sr">Everything is inside your private Skool community.</p>')
        R(r'<span class="mail-btn">Join the group</span>', '<span class="mail-btn">Join the Group</span>')
        R(r'<h3>Accept your Skool invite</h3>\s*<ol class="inv-steps">.*?</ol>\s*<p class="inv-note">.*?</p>',
          '<ol class="inv-steps">\n          <li><b>Step 1</b>Open your invitation email.</li>\n          <li><b>Step 2</b>Click Join the Group.</li>\n          <li><b>Step 3</b>Begin Day 1 of the challenge.</li>\n        </ol>\n        <!-- ===== Access button: link it to your Skool group URL ===== -->\n        <a class="btn btn-big access-btn" href="#">Access Your Challenge</a>')
    else:
        R(r'<section class="access">.*?</section>\s*', '')
    # no placeholder proof card on confirmation pages
    R(r'<section class="proof-one">.*?</section>\s*', '')
    # note from Chris
    if paid:
        R(r'<h2 class="sr">Before You Go, <em>Read This</em></h2>\s*<p class="sr">.*?</p>\s*<p class="sr">.*?</p>',
          '<h2 class="sr">A Quick Note <em>From Chris</em></h2>\n        <p class="sr">You don\'t have to figure everything out today.</p>\n        <p class="sr">Start with the first lesson, show up to the masterclass, and take the process one step at a time.</p>\n        <p class="sr">The important thing is that you\'re no longer just collecting information. You\'re beginning to put it into action.</p>\n        <p class="sr">See you inside!</p>')
    else:
        R(r'(<h2 class="sr">Before You Go, <em>Read This</em></h2>)\s*<p class="sr">.*?</p>\s*<p class="sr">.*?</p>',
          lambda m: m.group(1) + '\n        <p class="sr">You\'ve already taken the first step toward doing something about what\'s holding you back.</p>\n        <p class="sr">Now make the commitment to show up.</p>\n        <p class="sr">This isn\'t just another training to watch and forget. I\'m going to help you look at the patterns that may be keeping you stuck and show you how to start shifting them.</p>\n        <p class="sr">Looking forward to seeing you live.</p>')
    R(r'<div class="sample">.*?</div>', '<div class="sample">Design preview. ' + ('Version for people who bought the challenge.' if paid else 'Version for people who said no thanks.') + '</div>')
    css = """
/* copy round */
.conf-hero .lede + .lede{margin-top:8px}
.conf-hero .lede b{color:var(--ink);font-weight:600}
.note .host-grid p + p{margin-top:12px}
.access-btn{margin-top:22px}
@media(max-width:900px){.access-btn{width:100%}}
"""
    i = s.rindex('</style>', 0, s.index('</head>'))
    s = s[:i] + css + s[i:]
    return s

open('/home/user/site-src/confirmation.html', 'w').write(make('paid'))
open('/home/user/site-src/confirmation-free.html', 'w').write(make('free'))
print('confirmations ok')
