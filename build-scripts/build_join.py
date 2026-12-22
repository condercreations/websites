SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
ba = open(SP + '/build_audit.py').read()
exec(ba[:ba.index('out = {}')])
JOIN_URL = 'https://www.skool.com/REPLACE-WITH-YOUR-GROUP/about'
JOIN_JS = """<script>
/* Identity Shift /join: lets the AEvent Page Tracking script record the visit, then sends people to Skool.
   Waits for the page (and the AEvent script) to finish loading + 1.5 s. Never less than 3 s, never more than 6 s. */
(function(){
  var URL = '""" + JOIN_URL + """';   // <-- your Skool about page
  var MIN = 3000, MAX = 6000, AFTER_LOAD = 1500, t0 = Date.now(), done = false;
  var link = document.querySelector('.is-page [data-jn-link]'), fb = document.querySelector('.is-page [data-jn-fb]'), bar = document.querySelector('.is-page [data-jn-bar]');
  if (link) link.href = URL;
  if (bar) { bar.style.transition = 'width ' + (MIN/1000) + 's linear'; requestAnimationFrame(function(){ requestAnimationFrame(function(){ bar.style.width = '100%'; }); }); }
  function go(){ if (done) return; done = true; if (fb) fb.classList.add('on'); location.replace(URL); }
  function ready(){ setTimeout(go, Math.max(MIN - (Date.now() - t0), AFTER_LOAD)); }
  if (document.readyState === 'complete') ready(); else addEventListener('load', ready);
  setTimeout(go, MAX);
  setTimeout(function(){ if (fb) fb.classList.add('on'); }, MIN + 500);
})();
</script>
"""
css, body = page_parts(SRC + '/join.html'); body = common(body)
out = block(css, body, name='/join redirect page (body). Also paste the AEvent Page Tracking script (block 0c) into the page Header tracking code') + JOIN_JS + BANNER_CSS
open(OUT + '/blocks/36-join.html', 'w').write(out)
p = preview(out.replace(JOIN_URL, 'about:blank#skool'), '/join')
open(OUT + '/blocks/p-join.html', 'w').write(p)
print(len(out)//1024, 'KB')
