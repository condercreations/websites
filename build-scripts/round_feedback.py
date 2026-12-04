import re
D = '/home/user/site-src/'
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad/'

def edit(path, fn):
    s = open(path).read()
    s = fn(s)
    open(path, 'w').write(s)

def R(s, a, b, count=1, regex=False):
    if regex:
        assert re.search(a, s, re.S), 'no match: ' + a[:90]
        return re.sub(a, (lambda m: b(m)) if callable(b) else (lambda m: b), s, count=count, flags=re.S)
    assert a in s, 'no match: ' + a[:90]
    return s.replace(a, b) if count == 0 else s.replace(a, b, count)

def proof(n, lab='Client Result', head='Result Headline Goes Here', sub='Short description of the result.'):
    return ('<section class="proof-one"><div class="wrap"><div class="pf sr"><div class="pf-shot">Result screenshot ' + str(n) +
            '</div><div class="pf-txt"><span class="pf-lab">' + lab + '</span><b>' + head + '</b><p>' + sub + '</p></div></div></div></section>\n\n')

# Words that stay lowercase inside a Title Case label
SMALL = {'a', 'an', 'the', 'and', 'or', 'for', 'to', 'of', 'in', 'on', 'at', 'by'}

# ---------------- shared: no Zoom, title-case labels
def common(s):
    s = s.replace('75 Minutes on Zoom', '75 Minutes Online')
    s = s.replace('&middot; Live on Zoom</div>', '&middot; Live Online</div>')
    s = s.replace("det='Live on Zoom. Your link arrives by email and text.'", "det='Live online. Your access link arrives by email.'")
    pills = {
        '>The training<': '>The Training<', ">Who it's for<": ">Who It's For<", '>Meet your host<': '>Meet Your Host<',
        '>The details<': '>The Details<', ">What's inside<": ">What's Inside<", '>Your challenge<': '>Your Challenge<',
        '>Before the masterclass<': '>Before the Masterclass<', '>Your next steps<': '>Your Next Steps<', '>Before you go<': '>Before You Go<',
        '<i></i>Masterclass starts in<': '<i></i>Masterclass Starts In<', '<i></i>One-time offer<': '<i></i>One-Time Offer<',
        '>Free live bonus<': '>Free Live Bonus<', '>This is what you get:<': '>This Is What You Get:<', '>You get:<': '>You Get:<',
        '<i>3</i>Your access<': '<i>3</i>Your Access<', '>Hosted by<': '>Hosted By<',
        '>Instant access<': '>Instant Access<', '>After the masterclass<': '>After the Masterclass<', '>$1,000 value<': '>$1,000 Value<',
        '>Right now<': '>Right Now<', '>Before you join<': '>Before You Join<', '>Start now<': '>Start Now<',
        '>Check your email<': '>Check Your Email<', 'Tap for sound<': 'Tap for Sound<', 'Welcome video &middot; about 2 min<': 'Welcome Video &middot; About 2 Min<',
        '<em class="dot"></em>Masterclass replay<': '<em class="dot"></em>Masterclass Replay<', '<em class="dot"></em>Private community<': '<em class="dot"></em>Private Community<',
        '</svg> One-time payment<': '</svg> One-Time Payment<', '</svg> Instant access<': '</svg> Instant Access<', '</svg> Secure checkout<': '</svg> Secure Checkout<',
        '</svg> 3-day mini course<': '</svg> 3-Day Mini Course<', '</svg> Private community<': '</svg> Private Community<', '</svg> Masterclass replay<': '</svg> Masterclass Replay<',
        '>Free seat<': '>Free Seat<', '>Live masterclass<': '>Live Masterclass<', '>Masterclass replay<': '>Masterclass Replay<',
        '>3-day mini course<': '>3-Day Mini Course<', '>Private community<': '>Private Community<',
        '>Day 1</span><b>Identify your identity<': '>Day 1</span><b>Identify Your Identity<', '>Day 2</span><b>Define your next level<': '>Day 2</span><b>Define Your Next Level<',
        '>Day 3</span><b>Install the playbook<': '>Day 3</span><b>Install the Playbook<',
        "Client result &middot; ": 'Client Result &middot; ',
    }
    for a, b in pills.items():
        s = s.replace(a, b)
    return s

# ---------------- registration
def reg(s):
    s = common(s)
    s = R(s, '<small>100% Free &bull; Live Training + Q&amp;A</small>', '<small>Limited spots available</small>')
    s = R(s, 'our clients use to break through.</p>', 'our clients use to shift their identity and break through.</p>')
    s = R(s, '<b>$30M+</b><span>In sales</span>', '<b>$30M+</b><span>In sales generated</span>')
    s = R(s, '<p>Live on Zoom. Your access link will be sent after registration.</p>', '<p>Your access link will be sent after registration.</p>')
    li = ['The 75-Minute Live Masterclass', 'Practical Exercises + Live Q&amp;A', 'Identity Shift™ Meditation (Attend Live)']
    olds = ['The 75-minute live masterclass', 'Practical exercises + live Q&amp;A', 'Identity Shift™ Meditation (attend live)']
    for a, b in zip(olds, li):
        s = R(s, '</i>' + a + '</li>', '</i>' + b + '</li>', count=0)
    # proof back to six: after host, after details, after FAQ
    s = R(s, '<section class="logi">', proof(4) + '<section class="logi">')
    s = R(s, '<section class="faq">', proof(5) + '<section class="faq">')
    s = R(s, '<section class="seat-sec last"', proof(6) + '<section class="seat-sec last"')
    return s

# ---------------- order bump
def bump(s):
    s = common(s)
    s = R(s, ' Your free masterclass seat is reserved</div>', ' Your Free Masterclass Seat Is Reserved</div>')
    s = R(s, '<h3>Money Magnet Meditations</h3><p>Designed to remove subconscious blocks and increase your income.</p>',
          '<h3>Money Magnet Meditations™</h3><p>Designed to remove subconscious blocks limiting your income and performance.</p>')
    s = R(s, 'Everything you need to begin applying identity shifting instead of simply learning about it.',
          'Everything you need to begin shifting your identity instead of simply learning about it.')
    gets_old = ['The 3-Day Identity Shift™ Mini Course', 'Private Identity Shift™ Community', 'Full Masterclass Replay',
                'Bonus: The Reality Design Masterclass ($1,000 value)', 'Bonus: Money Magnet Meditations</li>']
    s = R(s, 'Bonus: The Reality Design Masterclass ($1,000 value)', 'Bonus: The Reality Design Masterclass ($1,000 Value)')
    s = R(s, 'Bonus: Money Magnet Meditations</li>', 'Bonus: Money Magnet Meditations™</li>')
    # proof card back, between "Everything inside" and the comparison table
    s = R(s, '<section class="cmp-sec">', proof(1) + '<section class="cmp-sec">')
    return s

# ---------------- confirmations
NOTE_CSS = """
/* feedback round: the video note */
.vnote{max-width:640px;margin:22px auto 0;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 22px;font-size:17px;line-height:1.5;font-weight:600;color:var(--ink);box-shadow:0 20px 60px -34px rgba(12,9,13,.22)}
.vnote b{color:var(--ink)}
.vnote .arw{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--acc);color:#0C090D;font-size:13px;margin-right:8px;vertical-align:-3px}
"""
def conf(s, paid):
    s = common(s)
    if paid:
        s = R(s, " You're all set!</div>", " You're All Set!</div>")
        s = R(s, '<p class="lede sr">Your masterclass seat is reserved, and your <b>3-Day Identity Shift™ Challenge</b> is ready.</p>\n    <p class="lede sr">Watch this quick message from Chris, add the masterclass to your calendar, and get started with Day 1.</p>',
              '<p class="lede sr">Your masterclass seat is reserved, and your access to the <b>3-Day Identity Shift™ Challenge</b> has been sent.</p>')
        note = '<p class="vnote sr"><span class="arw">&uarr;</span>Watch this quick message from Chris, add the masterclass to your calendar, and get started with Day 1 of your challenge.</p>'
        s = R(s, '<p>Your Zoom details and private community invitation are on their way.</p>', '<p>Your masterclass link and private community invitation are on their way.</p>')
    else:
        s = R(s, " You're registered!</div>", " You're Registered!</div>")
        s = R(s, '<p class="lede sr">Your seat for <b>Stop Getting in Your Own Way</b> is reserved.</p>\n    <p class="lede sr">Watch this quick message from Chris, then add the masterclass to your calendar.</p>',
              '<p class="lede sr">Your seat for the <b>Identity Shift™ Masterclass</b> is reserved.</p>')
        note = '<p class="vnote sr"><span class="arw">&uarr;</span>Watch this quick message from Chris, then add the masterclass to your calendar.</p>'
        s = R(s, '<h3>Watch for Your Zoom Link</h3>', '<h3>Watch for Your Masterclass Link</h3>')
        s = R(s, '<p class="zline sr">Your Zoom link will arrive by email.</p>', '<p class="zline sr">Your masterclass link will arrive by email.</p>')
    # the note goes right under the video
    s = R(s, r'(<div class="vframe sr".*?<div class="vcap">.*?</div>\s*</div>)', lambda m: m.group(1) + '\n    ' + note, regex=True)
    # proof card back, before the note from Chris
    s = R(s, '<section class="host note">', proof(1) + '<section class="host note">')
    i = s.rindex('</style>', 0, s.index('</head>'))
    return s[:i] + NOTE_CSS + s[i:]

edit(D + 'registration.html', reg)
edit(D + 'orderbump.html', bump)
edit(D + 'confirmation.html', lambda s: conf(s, True))
edit(D + 'confirmation-free.html', lambda s: conf(s, False))

# ---------------- kit pieces outside the pages
def kitjs(s):
    return R(s, "det = 'Live on Zoom. Your link arrives by email and text.'", "det = 'Live online. Your access link arrives by email.'")
edit(SP + 'kit.js', kitjs)
def builder(s):
    return R(s, '<p>Free registration &bull; Live on Zoom &bull; Limited to available capacity</p>', '<p>Limited spots available</p>')
edit(SP + 'build_kit.py', builder)
def builder2(s):
    return R(s, '<div class="eyebrow">Free live masterclass</div>', '<div class="eyebrow">Free Live Masterclass</div>')
edit(SP + 'build_kit.py', builder2)
print('all edits applied')
