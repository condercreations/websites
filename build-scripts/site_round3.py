import re, json
P = '/home/user/personal-site/site.html'
s = open(P).read()

def R(a, b, regex=False):
    global s
    if regex:
        assert re.search(a, s, re.S), 'no match: ' + a[:80]
        s = re.sub(a, lambda m: b, s, count=1, flags=re.S)
    else:
        assert a in s, 'no match: ' + a[:80]
        s = s.replace(a, b, 1)

# ---- hero
R('<span class="lab">Chris Conder</span>\n      <h1>Become The Person <em>Your Next Level Requires</em></h1>',
  '<span class="lab">Who Am I?</span>\n      <h1>Hey, I&rsquo;m <em>Chris Conder</em></h1>')
R('<p class="lede">I help entrepreneurs and professionals shift their identities so they can perform better, make more money, and have a greater impact.</p>',
  '<p class="lede">I help entrepreneurs and professionals shift their identities so they can perform better, make more money, and have a greater impact.</p>\n      <p class="lede lede2">Along the way I&rsquo;ve collected over $1 million in cash, sold over $30 million in products and services, and grown an audience of over 100,000 people.</p>')

# ---- about: headline, written bio, then the timeline
about = '''  <section class="about" id="about"><div class="wrap">
    <div class="head"><span class="lab">About</span><h2>My Journey <em>So Far</em></h2></div>
    <article class="bio">
      <p class="statement">I&rsquo;m An Entrepreneur, Father, Teacher, Mentor, Among Many Other Things Focused On Changing The World <em>One Person At A Time.</em></p>
      <p>At 18, I was struggling with self-sabotage, insecurity, drug charges, and the pressure of needing $10,000 in less than 30 days.</p>
      <p>Discovering identity shifting became a turning point in my life.</p>
      <p>Fast forward to now, I&rsquo;ve collected over $1 million in cash, sold over $30 million in products and services, grown an audience of over 100,000 people, and transformed how I showed up in my life and business.</p>
      <p>Now I help entrepreneurs and professionals shift their identities so they can perform better, make more money, and have a greater impact.</p>
      <div class="sign"><img data-img="sig" alt="Chris Conder signature"><span>Founder, Identity Shift&trade;</span></div>
    </article>
    <div class="tl" id="cc-tl"><div class="tl-line"><i></i></div></div>
  </div></section>'''
R(r'  <section class="about" id="about">.*?</section>', about, regex=True)

# ---- timeline photos
U = 'https://files.leadconnectorhq.com/file/'
photos = {'0–12': U+'6b11cc58ef302ee7b0c66c8f/0-12.png', '12–16': U+'6b11cc57927691569c5d63ea/12-16.png',
          '20–22': U+'6b11cc576afbbd33f36fd94e/20-22.png', '23–25': U+'6b11cc57ef302ee7b0c66c7a/23-25.png',
          '25–27': U+'6b11cc57ef302ee7b0c66c7a/25-27.png'.replace('6b11cc57ef302ee7b0c66c7a/25-27', '6b11cc5766f2f87a81110e7a/25-27'),
          'Today': U+'6b11cc5766f2f87a81110e6f/today.png', 'Next': U+'6b11cc57927691569c5d63f5/next.png'}
for k, u in photos.items():
    pat = r"(\['" + re.escape(k) + r"',\s*\[[^\]]*\],\s*)''\]"
    assert re.search(pat, s), k
    s = re.sub(pat, lambda m: m.group(1) + "'" + u + "']", s, count=1)
R("var img = e[2] ? '<div class=\"eimg\"><img src=\"'+esc(e[2])+'\"",
  "var img = e[2] ? '<div class=\"eimg\"><img src=\"'+esc((window.CC_MAP||{})[e[2]]||e[2])+'\"")

# ---- results: new headline + testimonial wall
R(r'<div class="head"><span class="lab">Results</span><h2>What Happens <em>After The Shift</em></h2></div>',
  '<div class="head"><span class="lab">Results</span><h2>Some Folks I&rsquo;ve <em>Helped So Far</em></h2></div>', regex=True)
R('    <div class="grid" id="cc-results"></div>',
  '''    <div class="grid" id="cc-results"></div>
    <h3 class="wall-title">In Their Words</h3>
    <div class="wall" id="cc-wall"></div>
    <div class="wall-more"><button type="button" id="cc-wall-more">Show All Testimonials</button></div>''')

css = '''
/* round 3: hero second line, written bio, testimonial wall, gray closing card */
.cc .hero .lede2{font-size:16px;margin-top:12px}
.cc .bio{max-width:820px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:28px;padding:48px 52px;box-shadow:0 20px 60px -34px rgba(12,9,13,.22)}
.cc .bio .statement{font-size:clamp(24px,2.6vw,30px);margin-bottom:22px}
.cc .bio p:not(.statement){font-size:17.5px;line-height:1.7;color:#3a3536}
.cc .bio p + p:not(.statement){margin-top:16px}
.cc .bio .sign{margin-top:30px;display:flex;flex-direction:column;align-items:flex-start;gap:6px}
.cc .bio .sign img{height:50px;width:auto}
.cc .bio .sign span{font-size:13px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--gray)}
.cc .tl{margin-top:64px}
.cc .wall-title{text-align:center;font-size:clamp(26px,3vw,34px);margin:72px 0 30px}
.cc .wall{columns:3 300px;column-gap:18px}
.cc .q{break-inside:avoid;background:#fff;border:1px solid var(--line);border-radius:22px;padding:22px 22px 20px;margin:0 0 18px;box-shadow:0 16px 40px -30px rgba(12,9,13,.25)}
.cc .q.hide{display:none}
.cc .q .who{display:flex;align-items:center;gap:12px}
.cc .q .av{flex:0 0 44px;width:44px;height:44px;border-radius:50%;object-fit:cover;background:var(--card)}
.cc .q .ini{flex:0 0 44px;width:44px;height:44px;border-radius:50%;background:var(--ink);color:var(--gold);display:grid;place-items:center;font-family:'Barlow',sans-serif;font-weight:700;font-size:16px}
.cc .q .nm{font-family:'Barlow',sans-serif;font-weight:700;font-size:18px;letter-spacing:-.01em}
.cc .q .stars{color:var(--gold);font-size:13px;letter-spacing:2px;margin-top:2px}
.cc .q .qt{font-family:'Barlow',sans-serif;font-weight:700;font-size:20px;line-height:1.2;margin-top:14px}
.cc .q .txt{margin-top:12px;font-size:15px;line-height:1.65;color:#3a3536}
.cc .q .txt p + p{margin-top:10px}
.cc .q.clamp .txt{display:-webkit-box;-webkit-line-clamp:7;-webkit-box-orient:vertical;overflow:hidden}
.cc .q .rm{margin-top:10px;background:none;border:0;padding:0;font:600 14px Poppins,sans-serif;color:var(--ink);text-decoration:underline;text-underline-offset:3px;cursor:pointer}
.cc .wall-more{text-align:center;margin-top:12px}
.cc .wall-more button{font:600 16px Poppins,sans-serif;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:999px;padding:14px 26px;cursor:pointer;box-shadow:0 10px 24px -16px rgba(12,9,13,.3)}
.cc .wall-more button:hover{border-color:var(--ink)}
@media(max-width:900px){.cc .bio{padding:30px 22px;border-radius:22px}.cc .bio .sign{align-items:center}.cc .bio .statement{text-align:center}.cc .wall{columns:1}}
'''
s = s.replace('\n@media(max-width:900px){', css + '\n@media(max-width:900px){', 1)
# remove the old intro/tl-title styling hooks that no longer exist
R('.cc .close .box{max-width:820px;margin:0 auto;background:var(--ink);color:#fff;border-radius:32px;padding:60px 40px}',
  '.cc .close .box{max-width:820px;margin:0 auto;background:linear-gradient(160deg,#6E6766 0%,#635D5C 45%,#4A4544 100%);color:#fff;border-radius:32px;padding:60px 40px}')
R('.cc .close p{color:#D9D4D3;', '.cc .close p{color:#E9E6E6;')

# ---- wall script
wall = json.load(open('/home/user/wall/wall.json'))
js = '''
  /* ===== Testimonials from your Testimonial.to Wall of Love ===== */
  var WALL = ''' + json.dumps(wall, ensure_ascii=False) + ''';
  var VISIBLE = 9;
  var wallEl = document.getElementById('cc-wall');
  wallEl.innerHTML = WALL.map(function(t, i){
    var ini = t.name.split(' ').map(function(w){return w[0];}).join('').slice(0,2).toUpperCase();
    var av = t.img ? '<img class="av" src="'+t.img+'" alt="'+esc(t.name)+'" loading="lazy">' : '<span class="ini">'+esc(ini)+'</span>';
    var long = t.body.join(' ').length > 420;
    return '<div class="q'+(long?' clamp':'')+(i>=VISIBLE?' hide':'')+'"><div class="who">'+av+'<div><div class="nm">'+esc(t.name)+'</div><div class="stars">★★★★★</div></div></div>'
      + (t.title ? '<div class="qt">'+esc(t.title)+'</div>' : '')
      + '<div class="txt">'+t.body.map(function(p){return '<p>'+esc(p)+'</p>';}).join('')+'</div>'
      + (long ? '<button type="button" class="rm">Read More</button>' : '') + '</div>';
  }).join('');
  wallEl.querySelectorAll('.rm').forEach(function(b){ b.addEventListener('click', function(){ var q=b.closest('.q'); var open=q.classList.toggle('clamp'); b.textContent = open ? 'Read More' : 'Show Less'; }); });
  var more = document.getElementById('cc-wall-more');
  if (WALL.length <= VISIBLE) more.parentNode.style.display='none';
  more.addEventListener('click', function(){ wallEl.querySelectorAll('.q.hide').forEach(function(q){q.classList.remove('hide');}); more.parentNode.style.display='none'; });
'''
a = "  document.querySelectorAll('.cc img[data-img]')"
R(a, js + a)
open(P, 'w').write(s)
print('ok')
