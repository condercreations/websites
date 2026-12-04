import re
U='https://files.leadconnectorhq.com/file/'
P={
 'aaron':(U+'6b11b7d30997e861a86ed4f2/aaron-saunders-photo-compressed.jpg','Aaron','From Procrastination &amp; Self-Doubt To $8K/Month In Commissions','Sales commissions reported by a coaching client.','50% 50%;transform:scale(3);transform-origin:45% 50%'),
 'grant':(U+'6b11cd79ef302ee7b0c69241/1610310212529.jpeg','Grant','More Earning Opportunities Than Ever Before','Productivity, relationships, and income opportunities transformed, as reported by a coaching client.','50% 30%'),
 'brett':(U+'6a24158cfc95b2454998ee86/brett-henry.png','Brett','$60K → $100K+/Month','Business revenue growth reported by a coaching client.','50% 40%'),
 'bj':(U+'6b11b626ab9c968c9ca815dd/bj-bucchino-photo.jpg','BJ','$1.5M+ In Deals Closed In 10 Days','More sales in 10 days than the previous two quarters combined, reported by a sales professional.','50% 45%;transform:scale(1.75);transform-origin:50% 50%'),
 'dylan':(U+'6b11b671927691569c59cedd/dylan-legendre-photo.jpg','Dylan','From Inconsistent Production To $30K+ Months','Sales performance improvement reported by a coaching client.','50% 30%'),
 'kyle':(U+'6b11b8743abd658855ed302e/kyle-smart-photo-2.jpg','Kyle','A Real Difference In My Business And Mindset','Business owner who got clear, aligned, and consistently focused on his goals.','50% 40%'),
}
def card(k):
    u,n,h,s,pos=P[k]
    return ('<section class="proof-one"><div class="wrap"><div class="pf sr"><div class="pf-shot has-img"><img src="'+u+'" alt="'+n+'" loading="lazy" style="object-position:'+pos+'"></div>'
            '<div class="pf-txt"><span class="pf-lab">Client Result &middot; '+n+'</span><b>'+h+'</b><p>'+s+'</p></div></div></div></section>')
CSS="""
/* proof photos */
.pf{grid-template-columns:300px minmax(0,1fr)!important}
.pf-shot.has-img{aspect-ratio:1/1;padding:0;border:0;overflow:hidden;background:var(--card-2)}
.pf-shot.has-img img{width:100%;height:100%;object-fit:cover;display:block}
@media(max-width:900px){.pf{grid-template-columns:minmax(0,1fr)!important}.pf-shot.has-img{aspect-ratio:4/3}}
"""
D='/home/user/site-src/'
PAT=r'<section class="proof-one">.*?</section>'
def apply(fn,order):
    s=open(D+fn).read()
    found=re.findall(PAT,s,re.S); assert len(found)==len(order),(fn,len(found))
    it=iter(order); s=re.sub(PAT,lambda m:card(next(it)),s,flags=re.S)
    if '/* proof photos */' not in s:
        i=s.rindex('</style>',0,s.index('</head>')); s=s[:i]+CSS+s[i:]
    open(D+fn,'w').write(s); print(fn,order)
apply('registration.html',['brett','aaron','bj','dylan','grant','kyle'])
apply('orderbump.html',['bj'])
apply('confirmation.html',['brett'])
apply('confirmation-free.html',['dylan'])
