import re,sys
def tc_text(t):
    # capitalize the first letter of every word; skip HTML entities (&amp;) and contractions (you're)
    return re.sub(r"(?<![&\w'’])([a-z])", lambda m: m.group(1).upper(), t)
def tc_inner(inner):
    return re.sub(r'>([^<]+)<', lambda m: '>' + tc_text(m.group(1)) + '<', '>' + inner + '<')[1:-1]
TARGETS = [
  r'(<h1\b[^>]*>)(.*?)(</h1>)', r'(<h2\b[^>]*>)(.*?)(</h2>)', r'(<h3\b[^>]*>)(.*?)(</h3>)',
  r'(<summary>)(.*?)(</summary>)',
  r'(<span class="pf-lab">)(.*?)(</span>)', r'(<div class="pf-txt"><span class="pf-lab">.*?</span><b>)(.*?)(</b>)',
  r'(<div class="eyebrow[^"]*">)(.*?)(</div>)', r'(<div class="seat-pill">)(.*?)(</div>)',
  r'(<div class="pill[^"]*">)(.*?)(</div>)', r'(<div class="saved[^"]*">)(.*?)(</div>)',
  r'(<div class="part-lab">)(.*?)(</div>)', r'(<div class="part-time">)(.*?)(</div>)', r'(<span class="bonus-chip">)(.*?)(</span>)',
  r'(<div class="seat-lab">)(.*?)(</div>)', r'(<div class="meta[^"]*">)(.*?)(</div>)', r'(<div class="incl[^"]*">)(.*?)(</div>)',
  r'(<div class="trust[^"]*">)(.*?)(</div>)', r'(<th scope="row">)(.*?)(</th>)', r'(<span class="hc-lab">)(.*?)(</span>)',
  r'(<span class="hr-lab">)(.*?)(</span>)', r'(<div class="seat-box">.*?<ul>)(.*?)(</ul>)', r'(<div class="host-role[^"]*">)(.*?)(</div>)',
  r'(<div class="b-chips">)(.*?)(</div>)', r'(<span class="dpill">)(.*?)(</span>)', r'(<div class="vcap">)(.*?)(</div>)',
  r'(<ol class="steps"[^>]*>)(.*?)(</ol>)', r'(<div class="stats">)(.*?)(</div></div>)',
]
for p in sys.argv[1:]:
    s=open(p).read()
    body_i=s.index('<body>'); head,body=s[:body_i],s[body_i:]
    for pat in TARGETS:
        body=re.sub(pat, lambda m: m.group(1)+tc_inner(m.group(2))+m.group(3), body, flags=re.S)
    # Zoom is back
    for a,b in [('75 Minutes Online','75 Minutes on Zoom'),('&middot; Live Online</div>','&middot; Live on Zoom</div>'),
                ('<p>Your access link will be sent after registration.</p>','<p>Live on Zoom. Your access link will be sent after registration.</p>')]:
        body=body.replace(a,b)
    body=body.replace("det='Live online. Your access link arrives by email.'","det='Live on Zoom. Your access link arrives by email.'")
    open(p,'w').write(head+body)
print('ok')
