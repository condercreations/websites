import re, json, html as H
SRC = '/home/user/personal-site/legal/'
OUT = '/home/user/legal-final/'
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad/'
IMGS = json.load(open(SP + 'imgs.json'))
IMGS['logo'] = IMGS['sig']

def tc(t):
    return re.sub(r"(?<![&\w'’])([a-z])", lambda m: m.group(1).upper(), t)

def parse(txt):
    lines = [l.strip() for l in txt.split('\n') if l.strip()]
    # drop page titles and the old site footer
    lines = [l for l in lines if l not in ('Privacy Policy', 'PRIVACY POLICY', 'Terms & Conditions', 'TERMS & CONDITIONS', 'All Rights Reserved')
             and not l.startswith('© Copyright')]
    out, ul = [], []
    def flush():
        if ul: out.append('<ul>' + ''.join('<li>' + H.escape(x) + '</li>' for x in ul) + '</ul>'); ul.clear()
    for l in lines:
        if l.startswith('•'):
            item = l.lstrip('•').strip()
            # a bullet that is really an intro sentence ends with ':'
            if item.endswith(':') and not ul:
                flush(); out.append('<p>' + H.escape(item) + '</p>')
            else:
                ul.append(item)
            continue
        flush()
        m = re.match(r'^(\d+)\.\s+(.*)$', l)
        if m:
            out.append('<h2><span class="n">' + m.group(1) + '</span>' + H.escape(tc(m.group(2))) + '</h2>'); continue
        m = re.match(r'^([a-z])\.\s+(.*)$', l)
        if m:
            out.append('<h3>' + H.escape(tc(m.group(2))) + '</h3>'); continue
        if l.startswith('Email:') or l.startswith('Address:'):
            k, v = l.split(':', 1)
            v = v.strip()
            if k == 'Email':
                v = '<a href="mailto:' + H.escape(v) + '">' + H.escape(v) + '</a>'
            else:
                v = H.escape(v)
            out.append('<p class="kv"><b>' + k + ':</b> ' + v + '</p>'); continue
        t = H.escape(l)
        t = t.replace('chris@chrisconder.com', '<a href="mailto:chris@chrisconder.com">chris@chrisconder.com</a>')
        out.append('<p>' + t + '</p>')
    flush()
    return '\n'.join(out)

CSS = """
.is-page{--bg:#EBEAEB;--ink:#0C090D;--gray:#635D5C;--gold:#F3BE53;--line:#D6D3D6;background:var(--bg);color:var(--ink);font-family:'Poppins',-apple-system,system-ui,sans-serif;-webkit-font-smoothing:antialiased;width:100%}
.is-page *{box-sizing:border-box;margin:0;padding:0}
.is-page .wrap{max-width:860px;margin:0 auto;padding:0 24px}
.is-page .top{padding:56px 0 8px;text-align:center}
.is-page .logo{height:44px;width:auto;display:inline-block}
.is-page .pill{display:inline-block;margin-top:34px;background:var(--ink);color:var(--gold);border-radius:999px;padding:7px 16px;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase}
.is-page .top{padding-top:64px!important}
.is-page footer nav{margin-top:0!important}
.is-page h1{font-family:'Barlow',sans-serif;font-weight:700;font-size:clamp(38px,5vw,52px);line-height:1.08;letter-spacing:-.02em;margin-top:16px}
.is-page .sub{color:var(--gray);font-size:16px;margin-top:12px}
.is-page .doc{background:#fff;border:1px solid var(--line);border-radius:24px;padding:44px 48px;margin:40px 0 72px;box-shadow:0 20px 60px -34px rgba(12,9,13,.22)}
.is-page .doc h2{font-family:'Barlow',sans-serif;font-weight:700;font-size:24px;line-height:1.2;letter-spacing:-.015em;margin-top:36px;display:flex;align-items:center;gap:12px}
.is-page .doc h2:first-child{margin-top:0}
.is-page .doc h2 .n{flex:0 0 32px;height:32px;border-radius:50%;background:var(--gold);color:var(--ink);display:grid;place-items:center;font-size:15px}
.is-page .doc h3{font-family:'Barlow',sans-serif;font-weight:700;font-size:18px;margin-top:20px}
.is-page .doc p{font-size:15.5px;line-height:1.65;color:#3a3536;margin-top:12px}
.is-page .doc ul{list-style:none;margin-top:12px;display:flex;flex-direction:column;gap:8px}
.is-page .doc li{position:relative;padding-left:22px;font-size:15.5px;line-height:1.6;color:#3a3536}
.is-page .doc li::before{content:"";position:absolute;left:4px;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--gold)}
.is-page .doc a{color:var(--ink);font-weight:600;text-decoration:underline;text-underline-offset:3px}
.is-page .doc .kv{margin-top:6px}
.is-page footer{border-top:1px solid var(--line);padding:34px 0 48px;text-align:center}
.is-page footer .logo{height:38px}
.is-page footer nav{display:flex;justify-content:center;gap:18px;margin-top:16px;font-size:14px}
.is-page footer nav a{color:var(--ink);text-decoration:none}
.is-page footer nav a[aria-current]{font-weight:600;text-decoration:underline;text-underline-offset:3px}
.is-page footer p{color:var(--gray);font-size:13px;margin-top:14px}
.is-page footer .mail{color:var(--ink);font-size:14px;font-weight:600;text-decoration:none}
@media(max-width:620px){.is-page .top{padding-top:40px}.is-page .doc{padding:28px 22px;border-radius:20px;margin:28px 0 56px}.is-page .doc h2{font-size:21px}}
"""
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:wght@700&family=Poppins:wght@400;500;600;700&display=swap">'

def page(slug, title, label):
    body = parse(open(SRC + slug + '.txt').read())
    nav = ('<a href="https://chrisconder.com/privacy"' + (' aria-current="page"' if slug == 'privacy' else '') + '>Privacy Policy</a>'
           '<a href="https://chrisconder.com/terms"' + (' aria-current="page"' if slug == 'terms' else '') + '>Terms</a>')
    block = ('<!-- Legal page (chrisconder.com): ' + title + ' page. Paste this whole block into one Custom Code element. -->\n' + FONTS +
             '\n<style>' + CSS + '</style>\n<div class="is-page">\n'
             '<section class="top"><div class="wrap">'
             '<div style="display:none"><span class="pill">' + label + '</span></div><h1>' + title + '</h1><p class="sub">Conder Creations LLC</p></div></section>\n'
             '<section><div class="wrap"><article class="doc">\n' + body + '\n</article></div></section>\n'
             '<footer><div class="wrap"><nav>' + nav + '</nav>'
             '<p><a class="mail" href="mailto:chris@chrisconder.com">chris@chrisconder.com</a></p><p>&copy; Conder Creations LLC. All rights reserved.</p></div></footer>\n</div>\n'
             '<script>(function(){var L=' + json.dumps(IMGS['logo']) + ';document.querySelectorAll(".is-page img[data-is=logo]").forEach(function(i){if(!i.getAttribute("src"))i.src=L;});})();</script>\n')
    return block

for slug, title, label in [('privacy', 'Privacy Policy', 'Legal'), ('terms', 'Terms &amp; Conditions', 'Legal')]:
    b = page(slug, title, label)
    n = {'privacy': 'privacy.html', 'terms': 'terms.html'}[slug]
    open(OUT + n, 'w').write(b)
    prev = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>' + title +
            '</title><style>html,body{margin:0;padding:0;background:#EBEAEB}</style></head><body>\n' + b + '</body></html>\n')
    open(OUT + 'preview-' + slug + '.html', 'w').write(prev)
    print(n, len(b) // 1024, 'KB')
