# Rebuilds the general booking funnel pages (/shift, /training, /success, /next) in the new audit-page style.
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
exec(open(SP + '/make_audit.py').read())      # CSS, page(), cards, wall, nexts_general, STAR5, CHECK ...

FACES = open(SP + '/faces_uri.txt').read()
def ic(path): return '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">' + path + '</svg>'
I_MIC = ic('<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2M12 19v3"/>')
I_TEMP = ic('<path d="M14 14.76V3.5a2.5 2.5 0 0 0-5 0v11.26a4.5 4.5 0 1 0 5 0z"/>')
I_BULB = ic('<path d="M9 18h6M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V17h8v-2.3A7 7 0 0 0 12 2z"/>')
I_UP = ic('<path d="m22 7-8.5 8.5-5-5L2 17"/><path d="M16 7h6v6"/>')
I_MAIL = ic('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>')
I_CLOCK = ic('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I_TARGET = ic('<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5"/>')

EXTRA = """
/* booking funnel pages */
.sv-video{max-width:860px;margin:30px auto 0}
.sv-video-lab{display:flex;justify-content:center;align-items:center;gap:8px;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase;margin-bottom:14px;color:var(--ink)}
.sv-frame{position:relative;aspect-ratio:16/9;border-radius:24px;overflow:hidden;background:#0C090D;box-shadow:0 40px 80px -40px rgba(0,0,0,.45)}
.sv-frame iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.sv-video p{text-align:center;color:var(--muted);font-size:14px;margin-top:12px}
.sv-covers{padding:40px 0 20px!important}
.sv-covers h2,.sv-steps h2{text-align:center;font-size:clamp(28px,3.2vw,40px)}
.sv-covers .ab-bl{margin-top:26px}
.sv-pills{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:22px}
.sv-pills span{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:9px 16px;font-size:14px;font-weight:600;color:var(--ink)}
.sv-pills span::before{content:"";width:7px;height:7px;border-radius:50%;background:#F3BE53}
.sv-audit{padding:70px 0!important}
.sv-audit .sec-sub{max-width:700px}
.sv-audit .parts{max-width:860px;margin:40px auto 0}
.sv-audit .part-card{grid-template-columns:1fr!important}.sv-audit .part-side{display:none!important}
.sv-audit .part-body p+p{margin-top:8px}
.sv-steps{padding:70px 0 30px!important}
.sv-steps .sec-sub{max-width:640px}
.sv-steps .ac-steps{margin-top:36px}
.sv-steps .ac-step-top small{letter-spacing:.12em}
.sv-reminder{max-width:760px;margin:26px auto 0}
.sv-book{padding:50px 0 10px!important;text-align:center}
.sv-book h2{font-size:clamp(28px,3.2vw,40px)}
.sv-book .sec-sub{margin-bottom:6px}
.sv-results{padding:60px 0 20px!important}
.sv-results h2{text-align:center}
.sv-results .ac-cards{margin-top:34px}
.sv-wall{padding:60px 0 90px!important}
.sv-wall h2{text-align:center;margin-bottom:34px}
.faq.sv-faq{padding:60px 0 40px!important}
.sv-faq .faq-list{margin-top:34px}
.sv-faq details p{white-space:normal}
.sv-faq .ab-cta{margin-top:40px}
.sv-cal{margin-top:26px;display:flex;flex-wrap:wrap;justify-content:center;gap:12px}
.sv-cal .btn{min-width:260px;color:#0C090D!important}
.sv-cal .btn.ghost{background:#fff!important;border:1.5px solid #0C090D;box-shadow:none}
.sv-cal .btn.ghost:hover{background:#0C090D!important;color:#F3BE53!important}
.sv-cal-note{text-align:center;color:var(--muted);font-size:14px;margin-top:14px}
.sv-hero-pill{display:inline-flex!important;align-items:center;gap:8px}
@media(max-width:900px){.sv-steps .ac-steps,.sv-success .ac-steps{grid-template-columns:1fr;max-width:520px}}
@media(max-width:620px){.sv-cal .btn{min-width:0;width:100%}.sv-audit .part-lab{white-space:normal}}
"""

def faq(qs, cta='', eb='Still Not Sure?'):
    items = ''.join('<details><summary>%s</summary>%s</details>' % (q, ''.join('<p>%s</p>' % p for p in a)) for q, a in qs)
    return '''<section class="faq sv-faq">
  <div class="wrap">
    <div class="eyebrow sr">''' + eb + '''</div>
    <h2 class="sr">Frequently Asked <em>Questions</em></h2>
    <div class="faq-list sr">''' + items + '''</div>''' + cta + '''
  </div>
</section>
'''

def video(src, label='Click Play To Learn More', note=''):
    return '<div class="sv-video sr"><div class="sv-video-lab">&#9654;&nbsp; ' + label + '</div><div class="sv-frame"><iframe src="' + src + '" title="Video" allow="autoplay; fullscreen" allowfullscreen loading="lazy"></iframe></div>' + ('<p>' + note + '</p>' if note else '') + '</div>'

def bl(items): return '<div class="ab-bl">' + ''.join('<div class="ab-bl-item sr"><span class="ab-bl-ic">%s</span><div><h3>%s</h3>%s</div></div>' % (i, h, ('<p>%s</p>' % p) if p else '') for i, h, p in items) + '</div>'

faces = '<div class="ab-faces sr"><img src="' + FACES + '" alt="Identity Shift clients" width="1001" height="98"><p>Trusted By High Achievers Since 2021</p>' + STAR5 + '</div>'
WARN_H1 = 'Warning: World&rsquo;s Top Entrepreneurs Agree, <em>Your Identity Is Holding Back Your Performance And Production</em>'
CTA = lambda t='Book Your Free Identity Audit&trade;': '<div class="ab-cta sr"><a class="btn btn-big" href="#book">' + t + '</a></div>'
DISC = '<p class="ac-disc">Results are not guaranteed and will vary based on individual effort, market conditions and other factors. The examples shown are exceptional results from past or current clients and are not intended to represent or guarantee that anyone will achieve the same results. Every person is different, and your level of success depends on your experience, dedication and hard work.</p>'

Q_WHO = ('Who Are You, Will This Work For Me, And Why Should I Listen To You?', ["I went from facing drug charges at 18 to collecting over $1,000,000 as an entrepreneur by 25. Not by finding a better strategy, but by identifying and shifting the identity that was holding me back. Since then I've helped over 100 business owners and salespeople do the same.", "The identity patterns driving self-sabotage show up the same way regardless of your industry. I've worked with coaches, consultants, real estate agents, loan officers, agency owners, salespeople and more. This isn't theory. It's what I've lived and what I teach every day."])
Q_KNOW = ("What If I Already Know What's Holding Me Back?", ["Most people think they know, but knowing the symptom isn't the same as knowing the root cause. The Identity Audit&trade; goes deeper than what you can usually see on your own. Most people are surprised by what actually comes up when we look at their identity patterns specifically."])

# ---------------- /shift ----------------
shift_faq = [
 ("Is This Actually Free? What's The Catch?", ["Yes. Completely free and no catch. The Identity Audit&trade; is a genuine 45-minute diagnostic session designed to give you real clarity on what's been holding you back.", "The reason I offer it is simple: when I show you exactly what's been holding you back and what it's going to take to fix it, the right people naturally want help implementing it. That's the only agenda. The audit gives you clarity, and what you do with that clarity is completely up to you."]),
 ("I've Tried Everything And Nothing Has Worked. Why Is This Different?", ["Because everything else you've tried worked at the surface level. It provided information without a lasting transformation. This audit identifies the specific identity patterns creating your self-sabotage and inconsistent results. Most people have never had that clearly mapped out for them. Once you see it, everything changes."]),
 Q_WHO,
 ("What If I'm Not Ready To Commit To Or Invest In Anything Yet?", ["That's completely fine. You don't need to be ready to commit to anything. The audit is free and you'll walk away with clarity and a game plan regardless. What you do with that clarity is up to you, whether it's alone or with my help.", "You just need to be ready to get honest about what's been holding you back. If and when the time is right to go deeper, you'll know exactly what that looks like."]),
 Q_KNOW,
 ("What Happens After The Call?", ["You'll walk away with a clear understanding of how your identity has been holding you back and a personalized game plan to break through.", "If you'd like my help implementing the plan and working together feels like the right next step, I'll walk you through exactly what that looks like inside Identity Shift&trade;. If not, you still leave with more clarity than you came in with."]),
 ("How Fast Will I See Results?", ["Some people have breakthroughs on the call itself. Others implement the game plan over the following weeks and see shifts in their execution, consistency and results almost immediately. The speed depends on how ready you are to do the work, but most people leave the audit with more clarity than they've had in months."]),
 ("What Is Identity Shift&trade;?", ["Identity Shift&trade; is identity shifting for entrepreneurs ready to increase their income, performance and impact. It's where we implement the Identity Shift Protocol&trade;, a proven framework to upgrade your self-image, reprogram limiting beliefs and embody the identity required for your next level of results.", "If after your Identity Audit&trade; we both feel it's a good fit, I'll walk you through exactly what's inside Identity Shift&trade; and how we can work together."]),
]
PARTS = [
 ('1st', "We'll Uncover What's Actually Holding You Back", ["Not the surface-level stuff. The real cause underneath it all. We'll look at the specific identity patterns that have been driving your self-sabotage and keeping your income and performance inconsistent.", "Most people have never had this clearly identified for them. It changes everything."]),
 ('2nd', "You'll See Why Everything Else Hasn't Worked", ["Why more strategy, more motivation and more information haven't moved the needle, and what actually creates lasting change in your behavior and results long term. Once you see this, you can't unsee it."]),
 ('3rd', "I'll Create Your Personalized Game Plan", ["A clear and specific next-steps plan built on your unique situation, so you leave knowing exactly what to focus on to start closing the gap between where you are and what you know you're capable of."]),
 ('4th', "Walk Away With Clarity And A Clear Path Forward", ["The breakthrough you've been craving is now in motion. If you want my help implementing your next steps, we'll discuss what working together looks like. Whether we work together or not, you'll leave with more clarity on your situation than you came in with."]),
]
parts_html = '<div class="parts"><div class="parts-line"><i></i></div>' + ''.join(
    '<div class="part sr"><div class="part-node">%d</div><div class="part-card"><div class="part-side"><div class="part-lab">%s</div></div><div class="part-body"><h3>%s</h3>%s</div></div></div>' % (n + 1, lab, h, ''.join('<p>%s</p>' % p for p in ps))
    for n, (lab, h, ps) in enumerate(PARTS)) + '</div>'

shift = '''<section class="hero ab-hero">
  <div class="wrap">
    <div class="eyebrow sr">Free Short Training</div>
    <h1 class="sr">''' + WARN_H1 + '''</h1>
    <p class="lede sr">Discover how you can shift it <b>(even if coaching, courses and content haven't worked for you).</b></p>
    ''' + video('https://www.loom.com/embed/1496e27aacb84587af3be33b9be41fee?hideEmbedTopBar=true&hide_owner=true&hide_title=true&hide_share=true&hide_speed=true') + '''
  </div>
</section>

<section class="sv-covers">
  <div class="wrap">
    <h2 class="sr">This Short Training <em>Covers</em></h2>
    ''' + bl([(I_MIC, 'What The Leading Experts Are Saying About &ldquo;Identity&rdquo;', ''), (I_TEMP, 'How Your &ldquo;Internal Thermostat&rdquo; Is Keeping You Stuck', ''), (I_BULB, 'The &ldquo;5th Grader&rdquo; Explanation Of Identity Shifting', ''), (I_UP, 'How Your Competitors Are 2&ndash;5x&rsquo;ing Their Results Very Fast', '')]) + '''
    ''' + CTA() + '''
  </div>
</section>

<section class="learn sv-audit">
  <div class="wrap">
    <div class="eyebrow sr">Your Free Identity Audit&trade;</div>
    <h2 class="sr">What Will Happen <em>During Your Audit</em></h2>
    <p class="sec-sub sr">This call doesn't cost you a dime and there's no catch. It's a 45-minute diagnostic session designed to give you more clarity on what's actually been holding you back than you've probably gotten from months of trying to figure it out on your own.</p>
    ''' + parts_html + '''
    ''' + CTA() + '''
  </div>
</section>

<section class="sv-steps">
  <div class="wrap">
    <div class="eyebrow sr">Your Next Steps</div>
    <h2 class="sr">Ready For Your <em>Audit?</em></h2>
    <p class="sec-sub sr">Getting started is simple.</p>
    <div class="ac-steps">
      <div class="ac-step sr"><div class="ac-step-top"><b>01</b><small>Right Now</small></div><h3>Book Your Spot</h3><p>Choose a time that works for you below. Spots are limited. I personally conduct every audit myself, so I can only take a limited number of calls each week. If you see availability, grab it now.</p></div>
      <div class="ac-step sr"><div class="ac-step-top"><b>02</b><small>On The Call</small></div><h3>Show Up Ready</h3><p>Come prepared to be honest about where you are, where you want to go and what's been getting in your way. The more open you are, the more valuable your audit will be.</p></div>
      <div class="ac-step sr"><div class="ac-step-top"><b>03</b><small>45 Minutes</small></div><h3>Get Clarity</h3><p>Walk away knowing exactly what's been holding you back and what it's going to take to break through.</p></div>
    </div>
    <div class="ab-note sv-reminder sr">''' + ALERT + '''<div><b>This is completely free. There's no catch and no pressure.</b> If after the call we both feel working together makes sense, and it's something we both want to do, I'll walk you through exactly what that looks like. If not, you still walk away with clarity and a game plan. Either way, you win.</div></div>
  </div>
</section>

<section class="sv-book">
  <div class="wrap">
    ''' + faces + '''
    <h2 class="sr" style="margin-top:40px">Book Your Free <em>Identity Audit&trade;</em></h2>
    <p class="sec-sub sr">Fill in your details below to get started.</p>
  </div>
  <div id="book"></div>
</section>
<!--FORM-->
''' + faq(shift_faq, CTA()) + '''
<section style="padding:0 0 60px!important"><div class="wrap">''' + DISC + '''</div></section>
'''

# ---------------- /training ----------------
training = '''<div class="ab-banner">Holiday Special Ends Dec 31: Save Up To 20% + Get An Extra 9 Months Free <b>Only 13 Of 15 Spots Left</b></div>

<section class="hero ab-hero">
  <div class="wrap">
    <div class="eyebrow sr">Established Business Owners &amp; Sales Professionals Only</div>
    <h1 class="sr">''' + WARN_H1 + '''</h1>
    <p class="lede sr">So I'll help you shift your identity in 30 days or less <b>(even if coaching, courses and content haven't worked for you).</b></p>
    ''' + video('https://www.tella.com/video/vid_cmwqtwz0p00n808jvdv142h85/embed?b=0&title=0&a=1&loop=0&t=0&muted=0&wt=0&o=1') + '''
    <div class="sv-pills sr"><span>$5K+ Monthly Income To Qualify</span><span>Application Required</span></div>
    ''' + CTA() + '''
  </div>
</section>

<section class="sv-results">
  <div class="wrap">
    ''' + faces + '''
    <h2 class="sr" style="margin-top:44px">Real People. <em>Real Results.</em></h2>
    <div class="ac-cards">''' + cards + '''</div>
  </div>
</section>

<section class="sv-book">
  <div class="wrap">
    <div class="eyebrow sr">Application Required</div>
    <h2 class="sr">Book Your Free <em>Identity Audit&trade;</em></h2>
    <p class="sec-sub sr">Pick a time that works for you and answer a few quick questions.</p>
  </div>
  <div id="book"></div>
</section>
<!--CALENDAR-->
<section class="sv-wall">
  <div class="wrap">
    <div class="eyebrow sr">Reviews</div>
    <h2 class="sr">What Others <em>Have Said</em></h2>
    ''' + wall + '''
    ''' + CTA() + '''
    ''' + DISC + '''
  </div>
</section>
'''

# ---------------- /success ----------------
success_faq = [
 ('What Is This Identity Audit&trade; I Just Booked?', ["The Identity Audit&trade; is a 60-minute diagnostic session designed to give you real clarity on what's been holding you back.", "The reason we offer it is simple: when we show you exactly what's been holding you back and what it's going to take to fix it, the right people naturally want help implementing it. That's the only agenda. The audit gives you clarity, and what you do with that clarity is completely up to you."]),
 Q_WHO,
 ('What Is The Identity Shift&trade; Accelerator?', ["Identity Shift&trade; is an identity shifting program for entrepreneurs ready to stop self-sabotaging and increase their income, performance and impact. It's where we implement the Identity Shift Protocol&trade;, a proven framework to upgrade your self-image, reprogram limiting beliefs and embody the identity required for your next level of results in 30 days or less."]),
 ("I've Tried Everything And Nothing Has Worked. Why Is This Different?", ["Because everything else you've tried worked at the surface level. It provided information without a lasting transformation. We identify and fix the specific identity-based patterns creating your self-sabotage and inconsistent results. Most people have never had that clearly mapped out for them. Once you see it, and know how to solve it, everything changes."]),
 ("What If I'm Not Sure I Want To Commit To Anything?", ["That's completely fine. We're not sure we want to commit to working with you either. As much as you're feeling us out, we're doing the same. We don't want to work with everyone, and we only offer to work with you if we're 100% sure we can help you.", "The good news? The Identity Audit&trade; is free and you'll walk away with clarity regardless. What you do with that clarity is up to you, whether it's alone or with our help. You just need to be ready to get honest about what's been holding you back."]),
 Q_KNOW,
 ('What Is The Cost Of Your Program?', ["Minimum investment is $1,000 USD. The final number depends on what you actually need, but for 80% of our clients that is the level of support we go with. Can't invest that? It's not the right fit, at least for now."]),
 ('How Fast Will I See Results In Your Program?', ["Some people have breakthroughs on the Identity Audit&trade; itself. Others start seeing shifts in their execution, consistency and results almost immediately after joining the program. The speed depends on how ready you are to do the work."]),
]
# Who Are You answer on /success used "over 100 entrepreneurs trusted me"
success_faq[1] = (Q_WHO[0], [Q_WHO[1][0].replace("Since then I've helped over 100 business owners and salespeople do the same.", "Since then over 100 entrepreneurs have trusted me to help them do the same."), Q_WHO[1][1]])

success = '''<section class="hero ab-hero">
  <div class="wrap">
    <div class="eyebrow sr">You're Booked!</div>
    <h1 class="sr">Watch This Video <em>Before Your Call</em></h1>
    <p class="lede sr">Watch it in full. It takes about 3 minutes at 2x speed, and it makes our call far more useful.</p>
    ''' + video('https://www.tella.tv/video/vid_cmup64vmt000704i60e833rsl/embed?b=0&title=0&a=1&loop=0&t=0&muted=0&wt=0&o=1', 'Watch This First') + '''
  </div>
</section>

<section class="ac-steps-sec sv-success">
  <div class="wrap">
    <div class="ac-steps">
      <div class="ac-step sr"><div class="ac-step-top"><b>01</b><small>Your Email</small></div><h3>Check Your Email</h3><p>Add the Google Meet call to your calendar and join from a quiet place.</p></div>
      <div class="ac-step sr"><div class="ac-step-top"><b>02</b><small>On Time</small></div><h3>Show Up</h3><p>No-shows without notice won't be rescheduled. If you can't make it, let us know ASAP.</p></div>
      <div class="ac-step sr"><div class="ac-step-top"><b>03</b><small>On The Call</small></div><h3>What We'll Cover</h3><p>We'll uncover how and why your identity is holding you back from the results you're capable of, and create a plan to help you shift your identity in 30 days or less.</p></div>
    </div>
    <!-- Calendar buttons use GoHighLevel's appointment merge fields. If they don't fill in, the buttons hide and the note shows. -->
    <div class="sv-cal sr" data-appt-cal><a class="btn btn-big" href="{{appointment.add_to_google_calendar}}" target="_blank" rel="noopener">Add To Google Calendar</a><a class="btn btn-big ghost" href="{{appointment.add_to_ical_outlook}}" target="_blank" rel="noopener">Add To iCal / Outlook</a></div>
    <p class="sv-cal-note sr" data-appt-note hidden>Use the add-to-calendar link in your confirmation email.</p>
  </div>
</section>
''' + faq(success_faq, eb='Before Your Call') + '''
<section style="padding:0 0 60px!important"><div class="wrap">''' + DISC + '''</div></section>
'''

for fn, title, body in [('book-shift.html', 'Short Training | Identity Shift&trade;', shift), ('book-training.html', 'Identity Shifting Training For Entrepreneurs | Identity Shift&trade;', training), ('book-success.html', "You're Booked! | Identity Shift&trade;", success), ('book-next.html', 'Thanks For Applying | Identity Shift&trade;', nexts_general)]:
    open(SRC + fn, 'w').write(page(title, body, EXTRA))
    print(fn, len(page(title, body, EXTRA)) // 1024, 'KB')
