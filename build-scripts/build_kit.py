import re, json, os, sys
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
SRC = '/home/user/site-src'
OUT = '/home/user/ghl-kit'
IMGS = json.load(open(SP + '/imgs.json'))
JS = open(SP + '/kit.js').read()
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,500;0,600;0,700;0,800;1,600;1,700&family=Poppins:wght@400;500;600;700&display=swap">'
W = '.is-page'

# ---------- CSS scoping ----------
def scope_sel(sel):
    sel = sel.strip()
    if not sel: return sel
    if sel in (':root', 'html', 'body'): return W
    if sel in ('*', 'body *'): return W + ',' + W + ' *'
    if sel.startswith('html ') or sel.startswith('body '): return W + ' ' + sel.split(' ', 1)[1]
    if sel.startswith(':root'): return W + sel[5:]
    return W + ' ' + sel

def split_top(css):
    """yield (prelude, body) for top-level blocks"""
    i, n, out = 0, len(css), []
    while i < n:
        j = css.find('{', i)
        if j < 0: break
        pre = css[i:j].strip()
        depth, k = 1, j + 1
        while k < n and depth:
            if css[k] == '{': depth += 1
            elif css[k] == '}': depth -= 1
            k += 1
        out.append((pre, css[j + 1:k - 1]))
        i = k
    return out

def scope_css(css):
    css = re.sub(r'/\*.*?\*/', '', css, flags=re.S)
    res = []
    for pre, body in split_top(css):
        if pre.startswith('@keyframes') or pre.startswith('@font-face'):
            res.append(pre + '{' + body + '}')
        elif pre.startswith('@media') or pre.startswith('@supports'):
            res.append(pre + '{' + scope_css(body) + '}')
        else:
            sels = []
            depth = 0; cur = ''
            for ch in pre:
                if ch == '(': depth += 1
                if ch == ')': depth -= 1
                if ch == ',' and depth == 0: sels.append(cur); cur = ''
                else: cur += ch
            sels.append(cur)
            res.append(','.join(scope_sel(s) for s in sels) + '{' + body.strip() + '}')
    return '\n'.join(res)

def page_parts(path):
    s = open(path).read()
    head, body = s.split('</head>', 1)
    css = '\n'.join(re.findall(r'<style[^>]*>(.*?)</style>', head, flags=re.S))
    body = body.split('<body>', 1)[1]
    body = body[:body.index('<script>')]
    body = re.sub(r'<div class="sample">.*?</div>\s*', '', body, count=1, flags=re.S)
    return css, body

BASE_EXTRA = '''
.is-page{background:var(--bg);color:var(--ink);font-family:'Poppins',-apple-system,system-ui,sans-serif;line-height:1.5;-webkit-font-smoothing:antialiased;overflow-x:clip;width:100%}
.is-page [hidden]{display:none!important}
.is-page img{max-width:100%}
.is-page a{text-decoration:none}
.is-page .nothanks{text-decoration:underline}
.is-page .sr:not(.sr-on){opacity:1;transform:none}
'''

def common(body):
    body = body.replace('7:00 PM EST', '7:00 PM CT')
    body = body.replace('data-date="long"', 'data-when="label"')
    body = re.sub(r'<img ([^>]*?)src="assets/chris.jpg"', r'<img \1data-is="photo"', body)
    body = re.sub(r'<img ([^>]*?)src="assets/identity-shift-logo.png"', r'<img \1data-is="logo"', body)
    body = re.sub(r'<img ([^>]*?)src="assets/signature.png"', r'<img \1data-is="sig"', body)
    return body

def block(css, html, with_assets=True, name=''):
    parts = ['<!-- Identity Shift funnel: %s. Paste this whole block into one Custom Code element. -->' % name]
    if with_assets:
        parts.append(FONTS)
        parts.append('<style>\n' + scope_css(css) + BASE_EXTRA + '</style>')
    parts.append('<div class="is-page">\n' + html.strip() + '\n</div>')
    if with_assets:
        parts.append('<script>window.IS_IMG=' + json.dumps(IMGS) + ';</script>')
        parts.append('<script>\n' + JS + '</script>')
    return '\n'.join(parts) + '\n'

def must(s, a, b):
    assert a in s, a[:90]
    return s.replace(a, b)

# ---------- Registration (split around GoHighLevel's Form element) ----------
css, body = page_parts(SRC + '/registration.html')
body = common(body)
body = body[:body.index('<div class="modal" id="modal"')]
assert 'id="modal"' not in body
body = re.sub(r'<button class="(btn[^"]*)" data-open>(.*?)</button>', r'<a class="\1" href="#register">\2</a>', body, flags=re.S)
assert 'data-open' not in body
body = body.replace('<section class="seat-sec" id="register">', '<section class="seat-sec">').replace('<section class="seat-sec last" id="register-2">', '<section class="seat-sec last">')
k = body.index('</section>', body.index('<section class="hero">')) + len('</section>')
form_top = """
<section class="form-top" id="register"><div class="wrap">
  <div class="eyebrow">Free Live Masterclass</div>
  <h2>Save Your <em>Free Seat</em></h2>
  <p class="sec-sub">Join me live to discover what's keeping you stuck and how to start breaking through.</p>
</div></section>"""
bar_end = '<div class="bar-line"><i></i></div>\n</div>'
assert bar_end in body[:k]
head_part = body[:k].replace(bar_end, bar_end + '\n<div class="bar-spacer" aria-hidden="true"></div>', 1)
regA = head_part + form_top
regB = '<div class="form-after"><div class="wrap"><p>Limited spots available</p></div></div>\n' + body[k:]
css_r = css + """
.bar{position:fixed!important;top:0;left:0;right:0;z-index:9999}
.bar-spacer{height:81px}
.form-top{padding:72px 0 28px!important;text-align:center}
.form-after{padding:18px 0 72px;text-align:center}
.form-after p{max-width:520px;margin:0 auto;line-height:1.7;font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
@media(max-width:900px){.form-top{padding:56px 0 24px!important}.form-after{padding-bottom:56px}}
"""
regA_block = block(css_r, regA, name='Registration page, PART 1 (goes ABOVE the Form)')
regB_block = block('', regB, with_assets=False, name='Registration page, PART 2 (goes BELOW the Form)')

# ---------- Order bump ----------
css, body = page_parts(SRC + '/orderbump.html')
body = common(body)
body = body.replace('<a class="nothanks" href="#">', '<a class="nothanks" href="/congrats-registered">')
i = body.index('<section class="seat-sec" id="order">')
j = body.index('</section>', i) + len('</section>')
order = body[i:j]
order = re.sub(r'\s*<form class="oform".*?</form>', '', order, flags=re.S)
order = re.sub(r'\s*<a class="nothanks light"[^>]*>.*?</a>', '', order, flags=re.S)
order = re.sub(r'\s*<p class="onote">.*?</p>', '', order, flags=re.S)
order = order.replace('<section class="seat-sec" id="order">', '<section class="seat-sec order-top" id="order">')
partA = body[:i] + order
rest = body[j:]
rest = rest.replace(' sr"', '"').replace('class="sr"', '')
partB = '<section class="after-order"><div class="wrap"><div class="guar"><div class="guar-ic"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div><div class="guar-txt"><b>7-Day 100% Money-Back Guarantee</b><p>Try the challenge. If it\'s not for you, email <a href="mailto:chris@chrisconder.com">chris@chrisconder.com</a> within 7 days of purchase and we\'ll refund every penny. No questions asked.</p></div></div><p class="onote2">One-time payment. No subscription.</p><a class="nothanks" href="/congrats-registered"><b>No thanks, take me to my confirmation.</b></a></div></section>\n' + rest
css_b = css + '''
.order-top{padding-bottom:28px!important}
.after-order{padding:0 0 72px!important;text-align:center}
@media(max-width:900px){.after-order{padding-bottom:56px!important}}
.onote2{font-size:13.5px;color:var(--muted);margin-bottom:10px}
.guar{max-width:460px;margin:-46px auto 18px;display:flex;gap:14px;align-items:flex-start;text-align:left;background:#fff;border:1px solid var(--line);border-radius:20px;padding:16px 18px}
.guar-ic{flex:0 0 46px;height:46px;border-radius:50%;background:var(--acc);color:#0C090D;display:grid;place-items:center}
.guar-txt b{display:block;font-family:'Barlow',sans-serif!important;font-size:18px;font-weight:700;color:var(--ink);line-height:1.2}
.guar-txt p{margin:4px 0 0;font-size:13.5px;line-height:1.55;color:var(--muted)}
.guar-txt a{color:var(--ink)!important;font-weight:600;text-decoration:underline!important}
'''
bumpA = block(css_b, partA, name='Order bump page, PART 1 (goes ABOVE the Order Form)')
bumpB = block('', partB, with_assets=False, name='Order bump page, PART 2 (goes BELOW the Order Form)')
bumpB = bumpB + open(SP + '/prefill.js').read()

# ---------- Confirmation ----------
css, body = page_parts(SRC + '/confirmation.html')
body = common(body)
body = body.replace('id="gcal"', 'id="is-gcal"').replace('id="ical"', 'id="is-ical"').replace('id="ocal"', 'id="is-ocal"')
body = must(body, '<div class="vframe sr" role="img" aria-label="Welcome video placeholder">',
            '<!-- ===== VIDEO: this frame gets swapped for your video embed ===== -->\n    <div class="vframe sr" role="img" aria-label="Welcome video placeholder">')
confA = block(css, body, name='Confirmation page, for people who BOUGHT the challenge')
css2, body2 = page_parts(SRC + '/confirmation-free.html')
body2 = common(body2)
body2 = body2.replace('id="gcal"', 'id="is-gcal"').replace('id="ical"', 'id="is-ical"').replace('id="ocal"', 'id="is-ocal"')
body2 = must(body2, '<div class="vframe sr" role="img" aria-label="Welcome video placeholder">',
            '<!-- ===== VIDEO: this frame gets swapped for your video embed ===== -->\n    <div class="vframe sr" role="img" aria-label="Welcome video placeholder">')
confB = block(css2, body2, name='Confirmation page, for people who said NO THANKS')
CLEAR = """<script>
/* Identity Shift: greet the registrant by first name (from the registration form, this browser only), then forget the saved details */
(function(){
  var d; try{ d=JSON.parse(localStorage.getItem('is_reg')||'null'); }catch(e){}
  var first = d && d.n ? String(d.n).trim().split(/\\s+/)[0] : '';
  if (first && first.length <= 30) {
    first = first.charAt(0).toUpperCase() + first.slice(1);
    var put = function(){ var els=document.querySelectorAll('.is-page [data-fname]'); for(var i=0;i<els.length;i++) els[i].textContent=', '+first; return els.length; };
    if (!put()) document.addEventListener('DOMContentLoaded', put);
  }
  try{ localStorage.removeItem('is_reg'); }catch(e){}
})();
</script>
"""
HIDE_OC = """<style>
/* Keep GoHighLevel's Order Confirmation element on the page (it fires the Meta Purchase event) but invisible and taking no space. */
[class*="c-order-confirmation"],[id^="order-confirmation"],[class*="order-confirmation-"]{position:absolute!important;width:1px!important;height:1px!important;margin:0!important;padding:0!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;clip-path:inset(50%)!important;white-space:nowrap!important;border:0!important;opacity:0!important;pointer-events:none!important}
[class*="c-section"]:has([id^="order-confirmation"]):not(:has(.is-page)),[class*="c-row"]:has([id^="order-confirmation"]):not(:has(.is-page)),[class*="c-section"]:has([class*="c-order-confirmation"]):not(:has(.is-page)){position:absolute!important;width:1px!important;height:1px!important;padding:0!important;margin:0!important;overflow:hidden!important;clip-path:inset(50%)!important}
</style>
"""
confA = confA + CLEAR + HIDE_OC
confB = confB + CLEAR

GHLFORM = open(SP + '/ghlform.css').read()
def add_form_css(b):
    i = b.index('</style>')
    return b[:i] + GHLFORM + b[i:]
regA_block = add_form_css(regA_block)
bumpA = add_form_css(bumpA)
files = {'1-registration-part1.html': regA_block, '1-registration-part2.html': regB_block, '2-orderbump-part1.html': bumpA, '3-orderbump-part2.html': bumpB,
         '4-confirmation-bought.html': confA, '5-confirmation-nothanks.html': confB, '1b-registration-aevent-form.html': open(SP + '/aevent_form.html').read()}
for k, v in files.items():
    open(OUT + '/blocks/' + k, 'w').write(v)
    print(k, len(v) // 1024, 'KB')

# ---------- previews (what GoHighLevel will show) ----------
def preview(inner, title):
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><style>html,body{margin:0;padding:0;background:#EBEAEB}#kit-back{position:fixed;left:16px;bottom:16px;z-index:100000;display:none;font:600 14px Poppins,system-ui,sans-serif;background:#0C090D;color:#F3BE53;text-decoration:none;border-radius:999px;padding:11px 18px;box-shadow:0 10px 24px -10px rgba(0,0,0,.5)}</style></head><body>\n%s\n<a id="kit-back" href="../">&larr; Back to kit</a><script>(function(){var b=document.getElementById("kit-back");if(window.top===window){b.style.display="inline-block";b.onclick=function(e){if(history.length>1){e.preventDefault();history.back();}};}})();</script>\n</body></html>\n' % (title, inner)
mock_form = '''<div class="is-page"><section style="padding:0"><div class="wrap"><div style="max-width:460px;margin:0 auto" aria-label="Stand-in for your GoHighLevel form"><label style="display:block;font:500 13.5px Poppins,sans-serif;color:#0C090D;margin-top:14px;text-align:left;margin-top:0">First Name<div style="width:100%;font:15px Poppins,sans-serif;padding:14px 20px;border-radius:999px;border:1px solid #D6D3D6;background:#fff;color:#9B9597;margin-top:6px">First Name</div></label><label style="display:block;font:500 13.5px Poppins,sans-serif;color:#0C090D;margin-top:14px;text-align:left">Email Address<div style="width:100%;font:15px Poppins,sans-serif;padding:14px 20px;border-radius:999px;border:1px solid #D6D3D6;background:#fff;color:#9B9597;margin-top:6px">Email Address</div></label><label style="display:block;font:500 13.5px Poppins,sans-serif;color:#0C090D;margin-top:14px;text-align:left">Phone Number<div style="width:100%;font:15px Poppins,sans-serif;padding:14px 20px;border-radius:999px;border:1px solid #D6D3D6;background:#fff;color:#9B9597;margin-top:6px">Phone Number</div></label><div style="display:flex;gap:10px;align-items:flex-start;margin-top:14px;text-align:left;font:12.5px/1.5 Poppins,sans-serif;color:#635D5C"><span style="flex:0 0 16px;height:16px;border:1.5px solid #BDB8BB;border-radius:4px;background:#fff;margin-top:2px"></span>Yes, text me reminders about the masterclass. Msg &amp; data rates may apply. Reply STOP to opt out.</div><div style="margin-top:18px;background:#F3BE53;color:#0C090D;font:600 17px Poppins,sans-serif;border-radius:999px;padding:17px 20px;text-align:center;box-shadow:0 10px 24px -12px rgba(243,190,83,.7)">Save My Free Seat</div><p style="margin:10px 0 0;font:12px Poppins,sans-serif;color:#9B9597;text-align:center">Preview stand-in. In GoHighLevel this is your Webinar Form.</p></div></div></section></div>'''
mock_order = '''<div class="is-page"><section style="padding:0 0 8px"><div class="wrap"><div style="max-width:460px;margin:0 auto;background:#F5F4F5;border:2px dashed #BDB8BB;border-radius:22px;padding:28px 24px;text-align:center;font-size:14px;color:#635D5C"><b style="display:block;color:#0C090D;font-size:16px;margin-bottom:6px">GoHighLevel Order Form goes here</b>Name, email, card details and the "Yes! Add the Challenge" button come from GoHighLevel's Order Form element.</div></div></section></div>'''
prev = {'p-registration.html': preview(regA_block + open(SP + '/aevent_form.html').read() + regB_block, 'Registration'),
        'p-orderbump.html': preview(bumpA + mock_order + bumpB, 'Order bump'),
        'p-confirmation-bought.html': preview(confA, 'Confirmation (bought)'),
        'p-confirmation-nothanks.html': preview(confB, 'Confirmation (no thanks)')}
for k, v in prev.items():
    open(OUT + '/blocks/' + k, 'w').write(v)
print('ok')
