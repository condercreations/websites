# Swap each testimonial photo URL in the kit previews for its embedded copy, matched by the photo's URL file name.
import re, glob, hashlib
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
IMG = r'<img([^>]*?)src="([^"]+)"([^>]*?)alt="([^"]*)"'
# alt -> data URI, taken from the last known-good previews
amap = {}
for f in glob.glob(SP + '/goodprev/*.html'):
    for pre, src, mid, alt in re.findall(IMG, open(f).read()):
        if src.startswith('data:image') and alt not in amap: amap[alt] = src
print('known photos:', sorted(amap))
for name in ['p-registration', 'p-orderbump', 'p-confirmation-bought', 'p-confirmation-nothanks', 'p-audit-book', 'p-audit-confirmed', 'p-audit-next-steps', 'p-shift', 'p-training', 'p-success', 'p-next']:
    p = '/home/user/ghl-kit/blocks/%s.html' % name
    s = open(p).read()
    def rep(m):
        pre, src, mid, alt = m.groups()
        if 'leadconnectorhq' in src and alt in amap: src = amap[alt]
        elif 'leadconnectorhq' in src: print('  no embed for', alt, 'in', name)
        return '<img%ssrc="%s"%salt="%s"' % (pre, src, mid, alt)
    s = re.sub(IMG, rep, s)
    open(p, 'w').write(s)
    ph = [(a, hashlib.md5(u.encode()).hexdigest()[:6]) for _, u, _, a in re.findall(IMG, s)]
    print(name, ph)
