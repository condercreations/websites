# Paste-ready GoHighLevel blocks + previews for /shift, /training, /success, /next
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
ba = open(SP + '/build_audit.py').read()
exec(ba[:ba.index('out = {}')])          # helpers + WALL_JS, CONSULT_JS, BANNER_CSS
APPT_JS = """<script>
/* Identity Shift /success: hide the calendar buttons if GoHighLevel didn't fill the appointment links */
(function(){ var w=document.querySelector('.is-page [data-appt-cal]'), n=document.querySelector('.is-page [data-appt-note]'); if(!w) return;
  var bad=[].some.call(w.querySelectorAll('a'),function(a){var h=a.getAttribute('href')||'';return !h||h.indexOf('{{')>-1||h.indexOf('appointment.')>-1;});
  if(bad){ w.style.display='none'; if(n) n.hidden=false; } })();
</script>
"""
out = {}
css, body = page_parts(SRC + '/book-shift.html'); body = common(body); a, b = body.split('<!--FORM-->')
out['30-shift-part1.html'] = block(css, a, name='/shift short training page, PART 1 (goes ABOVE the Form)')
out['31-shift-part2.html'] = block('', b, with_assets=False, name='/shift PART 2 (goes BELOW the Form)')
css, body = page_parts(SRC + '/book-training.html'); body = common(body); a, b = body.split('<!--CALENDAR-->')
out['32-training-part1.html'] = block(css, a, name='/training page, PART 1 (goes ABOVE the Calendar)') + BANNER_CSS
out['33-training-part2.html'] = block('', b, with_assets=False, name='/training PART 2 (goes BELOW the Calendar)') + WALL_JS
css, body = page_parts(SRC + '/book-success.html'); body = common(body)
out['34-success.html'] = block(css, body, name='/success booked page') + APPT_JS
css, body = page_parts(SRC + '/book-next.html'); body = common(body)
out['35-next.html'] = block(css, body, name='/next page: 3 options for people who are not a fit (replaces the survey page)') + CONSULT_JS
for k, v in out.items():
    open(OUT + '/blocks/' + k, 'w').write(v); print(k, len(v)//1024, 'KB')
def mock(t, d):
    return '<div class="is-page"><section style="padding:10px 0"><div class="wrap"><div style="max-width:760px;margin:0 auto;background:#fff;border:1px solid #D6D3D6;border-radius:24px;padding:34px 30px;text-align:center;font:15px Poppins,sans-serif;color:#635D5C"><b style="display:block;color:#0C090D;font:700 22px Barlow,sans-serif;margin-bottom:8px">' + t + '</b>' + d + '</div></div></section></div>'
prev = {'p-shift.html': preview(out['30-shift-part1.html'] + mock('Your GoHighLevel Form Goes Here', 'The same form that is on /shift today.') + out['31-shift-part2.html'], '/shift'),
        'p-training.html': preview(out['32-training-part1.html'] + mock('Your GoHighLevel Calendar Goes Here', 'The same calendar that is on /training today.') + out['33-training-part2.html'], '/training'),
        'p-success.html': preview(out['34-success.html'], '/success'),
        'p-next.html': preview(out['35-next.html'], '/next')}
for k, v in prev.items(): open(OUT + '/blocks/' + k, 'w').write(v)
print('ok')
