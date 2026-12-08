# preview for the alternate /offer layout only (does not touch the kit's paste blocks)
SP='/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
BA=open(SP+'/build_audit.py').read()
exec(BA[:BA.index("out = {}")])
exec(BA[BA.index("mock_cal = '''"):BA.index("prev = {")])
css, body = page_parts(SRC + '/audit-book-alt2.html'); body = common(body)
a,b = body.split('<!--CALENDAR-->')
p1 = block(css, a, name='alt part 1') + DATE_JS + "<script>(function(){function f(){var b=document.querySelector('.is-page .ab-sticky'),s=document.querySelector('.is-page .ab-sticky-space');if(b&&s)s.style.height=b.offsetHeight+'px';}f();addEventListener('resize',f);setTimeout(f,800);})();</script>\n" + '<style>\n' + open(SP+'/offer_fix.css').read() + '</style>\n'
p2 = block('', b, with_assets=False, name='alt part 2')
open(OUT+'/blocks/p-audit-book-alt2.html','w').write(preview(p1+mock_cal+p2,'Identity Audit booking (timeline layout)'))
print('alt preview ok')
