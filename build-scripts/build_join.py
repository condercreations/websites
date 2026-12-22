SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
ba = open(SP + '/build_audit.py').read()
exec(ba[:ba.index('out = {}')])
JOIN_URL = 'https://skool.com/identityshift'
JOIN_JS = """<script>
/* Identity Shift /join: waits until AEvent's Page Tracking has actually recorded the visit, then sends people to Skool.
   - Link with ?r=<registrant ID>: redirects as soon as AEvent's tracking call finishes (normally about 1 to 2 s).
   - Link without it: AEvent can't tell who the visitor is, so it simply redirects after 2 s.
   - Safety net: never waits more than 8 s. A "Click Here To Join" button shows if the redirect hasn't happened. */
(function(){
  var URL = '""" + JOIN_URL + """';   // <-- your Skool about page
  var MIN = 2000, MAX = 8000, t0 = Date.now(), done = false;
  var hasR = /[?&]r=[^&]+/.test(location.search);
  var link = document.querySelector('.is-page [data-jn-link]'), fb = document.querySelector('.is-page [data-jn-fb]'), bar = document.querySelector('.is-page [data-jn-bar]');
  if (link) link.href = URL;
  if (bar) { bar.style.transition = 'width ' + (hasR ? 2.5 : 2) + 's ease-out'; requestAnimationFrame(function(){ requestAnimationFrame(function(){ bar.style.width = hasR ? '90%' : '100%'; }); }); }
  function go(){ if (done) return; done = true; if (bar) { bar.style.transition = 'width .25s'; bar.style.width = '100%'; }
    setTimeout(function(){ location.replace(URL); }, Math.max(250, MIN - (Date.now() - t0))); }
  function tracked(){ try { return performance.getEntriesByType('resource').some(function(e){ return e.name.indexOf('aevent.com/pixel') > -1; }); } catch(e) { return false; } }
  if (hasR) { var iv = setInterval(function(){ if (tracked()) { clearInterval(iv); setTimeout(go, 200); } }, 100); }
  else setTimeout(go, MIN);
  setTimeout(go, MAX);
  setTimeout(function(){ if (fb) fb.classList.add('on'); }, MIN + 2000);
})();
</script>
"""
css, body = page_parts(SRC + '/join.html'); body = common(body)
out = block(css, body, name='/join redirect page (body). Also paste the AEvent Page Tracking script (block 0c) into the page Header tracking code') + JOIN_JS + BANNER_CSS
open(OUT + '/blocks/36-join.html', 'w').write(out)
# Preview: never leave the kit. Show where it would go instead of redirecting.
pv = out.replace("location.replace(URL);", "if (fb) fb.classList.add('on'); var n=document.createElement('p'); n.style.cssText='margin-top:14px;font-size:13px;color:#635D5C'; n.textContent='Preview only: on the live page this now redirects to ' + URL; (fb||document.body).appendChild(n);")
pv = pv.replace("if (link) link.href = URL;", "if (link) { link.href = URL; link.target = '_blank'; link.rel = 'noopener'; }")
p = preview(pv, '/join')
open(OUT + '/blocks/p-join.html', 'w').write(p)
print(len(out)//1024, 'KB')
