# Paste-ready GoHighLevel blocks + previews for the Identity Audit pages
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
src = open(SP + '/build_kit.py').read()
exec(src[:src.index('# ---------- Registration')])   # shared helpers: page_parts, common, block, scope_css ...
src2 = src[src.index('# ---------- previews'):]
exec(src2[:src2.index('mock_form')])                   # preview()

DATE_JS = r"""<script>
/* Identity Shift /offer: the offer belongs to the most recent Tuesday masterclass, switching at midnight Central on
   masterclass day. The bonuses expire 7 days after that masterclass (next Tuesday, 7 PM Central). Shown in the
   visitor's own time zone. Nothing to change by hand: it rolls over every week. */
(function(){
  var tz='America/Chicago', fmt=new Intl.DateTimeFormat('en-US',{timeZone:tz,year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',second:'numeric',hourCycle:'h23',weekday:'short'});
  function parts(t){var o={};fmt.formatToParts(new Date(t)).forEach(function(p){o[p.type]=p.value;});return o;}
  function wallToUtc(y,mo,d,h,mi){var target=Date.UTC(y,mo,d,h,mi),g=target;for(var i=0;i<3;i++){var p=parts(g);g+=target-Date.UTC(+p.year,+p.month-1,+p.day,+p.hour%24,+p.minute,+p.second);}return g;}
  var mc, ends;
  function compute(){
    var p=parts(Date.now()), wd={Sun:0,Mon:1,Tue:2,Wed:3,Thu:4,Fri:5,Sat:6}[p.weekday], back=(wd-2+7)%7;
    mc=wallToUtc(+p.year,+p.month-1,+p.day-back,19,0);          // this week's masterclass (from midnight Tuesday on)
    ends=wallToUtc(+p.year,+p.month-1,+p.day-back+7,19,0);      // offer ends next Tuesday 7 PM Central
  }
  function pad(n){return (n<10?'0':'')+n;}
  function put(){
    var d=new Date(mc), day=d.toLocaleDateString('en-US',{weekday:'long'}), s=d.toLocaleDateString('en-US',{month:'short',day:'numeric'}), l=d.toLocaleDateString('en-US',{month:'long',day:'numeric'});
    document.querySelectorAll('.is-page [data-mc-date]').forEach(function(e){e.textContent=day+', '+s;});
    document.querySelectorAll('.is-page [data-mc-date-long]').forEach(function(e){e.textContent=day+', '+l+'’s';});
  }
  function tick(){
    if(Date.now()>=ends) compute();
    var x=Math.max(0,Math.floor((ends-Date.now())/1000)), v={d:pad(Math.floor(x/86400)),h:pad(Math.floor(x%86400/3600)),m:pad(Math.floor(x%3600/60)),s:pad(x%60)};
    document.querySelectorAll('.is-page [data-ocd]').forEach(function(e){var t=v[e.getAttribute('data-ocd')]; if(e.textContent!==t) e.textContent=t;});
    put();
  }
  compute(); tick(); setInterval(tick,1000);
})();
</script>
"""
WALL_JS = """<script>
(function(){ document.querySelectorAll('#ac-wall .ac-q.clamp').forEach(function(q){ var t=q.querySelector('.txt'); if(!t) return; var r=document.createElement('button'); r.type='button'; r.className='rm'; r.textContent='Read More'; r.onclick=function(){ q.classList.remove('clamp'); r.remove(); }; q.appendChild(r); requestAnimationFrame(function(){ if(t.scrollHeight<=t.clientHeight+2){ q.classList.remove('clamp'); r.remove(); } }); }); })();
(function(){ var b=document.getElementById('ac-more'); if(!b) return; b.addEventListener('click',function(){ document.querySelectorAll('#ac-wall .ac-q.hide').forEach(function(q){q.classList.remove('hide');}); b.parentNode.style.display='none'; }); })();
</script>
"""
# ===== Identity Shift Consult calendar for the pop-up on /nextsteps =====
CONSULT_URL = "https://go.chrisconder.com/widget/booking/9W09XD6sdaKz5cV71gZM"   # paste the consult calendar's booking link here, e.g. https://<calendar domain>/widget/booking/XXXX
CONSULT_JS = """<script>
/* Identity Shift: "Book A Quick Consult" opens a pop-up with the consult calendar (loaded only when opened) */
(function(){
  var URL = '""" + CONSULT_URL + """';
  var m = document.getElementById('an-consult'); if (!m) return;
  var cal = m.querySelector('[data-consult-cal]'), loaded = false;
  function load(){ if (loaded) return; loaded = true;
    if (!URL) { cal.innerHTML = '<div class="an-modal-ph"><b>Consult calendar goes here</b><br>Add the calendar link to the page code.</div>'; return; }
    var f = document.createElement('iframe'); f.src = URL; f.title = 'Book a quick consult'; f.setAttribute('scrolling','no'); f.setAttribute('allow','payment'); f.id = 'GwL1Lys44IiO3ULxdhpm_' + Date.now(); cal.appendChild(f);
    var s = document.createElement('script'); s.src = 'https://go.chrisconder.com/js/form_embed.js'; s.async = true; document.body.appendChild(s); }
  function open(){ load(); m.hidden = false; m.setAttribute('aria-hidden','false'); document.documentElement.style.overflow = 'hidden'; }
  function close(){ m.hidden = true; m.setAttribute('aria-hidden','true'); document.documentElement.style.overflow = ''; }
  document.querySelectorAll('[data-consult-open]').forEach(function(b){ b.addEventListener('click', open); });
  m.querySelectorAll('[data-consult-close]').forEach(function(b){ b.addEventListener('click', close); });
  document.addEventListener('keydown', function(e){ if (e.key === 'Escape' && !m.hidden) close(); });
  if (location.hash === '#consult') open();
})();
</script>
"""
BANNER_CSS = """<style>
/* full-width top banner even when GoHighLevel's section is not full width */
.is-page .ab-banner{margin-left:calc(50% - 50vw)!important;margin-right:calc(50% - 50vw)!important}
.is-page:has(.ab-banner){overflow-x:visible!important}
html,body{overflow-x:hidden}
</style>
"""
STICKY_JS = "<script>(function(){function f(){var b=document.querySelector('.is-page .ab-sticky'),s=document.querySelector('.is-page .ab-sticky-space');if(b&&s)s.style.height=b.offsetHeight+'px';}f();addEventListener('resize',f);setTimeout(f,800);})();</script>\n"
CAL_CSS = ""
out = {}
# /audit-book: split around GoHighLevel's calendar
css, body = page_parts(SRC + '/audit-book-alt2.html'); body = common(body)   # current layout: pinned bar, timeline bonuses, form after the countdown
a, b = body.split('<!--CALENDAR-->')
out['20-audit-book-part1.html'] = block(css, a, name='Identity Audit booking page (masterclass attendees), PART 1 (goes ABOVE the Calendar)') + DATE_JS + STICKY_JS + '<style>\n' + open(SP + '/offer_fix.css').read() + '</style>\n'
out['21-audit-book-part2.html'] = block('', b, with_assets=False, name='Identity Audit booking page, PART 2 (goes BELOW the Calendar)')
css, body = page_parts(SRC + '/audit-confirmed.html'); body = common(body)
out['22-audit-confirmed.html'] = block(css, body, name='Identity Audit confirmed page') + WALL_JS + BANNER_CSS
css, body = page_parts(SRC + '/audit-next-steps.html'); body = common(body)
out['23-audit-next-steps.html'] = block(css, body, name='Identity Audit next steps page (not a fit yet)') + CONSULT_JS
css, body = page_parts(SRC + '/audit-next-steps-general.html'); body = common(body)
out['24-next-steps-general.html'] = block(css, body, name='Next steps page, GENERAL version (saved for the future general booking funnel)') + CONSULT_JS
for k, v in out.items():
    open(OUT + '/blocks/' + k, 'w').write(v); print(k, len(v)//1024, 'KB')
mock_cal = '''<div class="is-page"><section style="padding:10px 0 10px"><div class="wrap"><div style="max-width:760px;margin:0 auto;background:#fff;border:1px solid #D6D3D6;border-radius:24px;padding:34px 30px;text-align:center;font:15px Poppins,sans-serif;color:#635D5C;box-shadow:0 30px 70px -40px rgba(12,9,13,.35)"><b style="display:block;color:#0C090D;font:700 22px Barlow,sans-serif;margin-bottom:8px">Your GoHighLevel Calendar Goes Here</b>Name, phone, email and the screening questions first. Qualified people pick a time and land on /confirmed. Everyone else goes to /nextsteps.<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px;max-width:420px;margin:22px auto 0">''' + ''.join('<span style="aspect-ratio:1;border-radius:10px;background:%s"></span>' % ('#F3BE53' if i in (9,10,16) else '#EBEAEB') for i in range(21)) + '''</div></div></div></section></div>'''
prev = {'p-audit-book.html': preview(out['20-audit-book-part1.html'] + mock_cal + out['21-audit-book-part2.html'], 'Identity Audit booking'),
        'p-audit-confirmed.html': preview(out['22-audit-confirmed.html'], 'Identity Audit confirmed'),
        'p-audit-next-steps.html': preview(out['23-audit-next-steps.html'], 'Identity Audit next steps')}
for k, v in prev.items(): open(OUT + '/blocks/' + k, 'w').write(v)
print('ok')
