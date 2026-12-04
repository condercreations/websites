import json,re
SP='/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad/'
IMGS=json.load(open(SP+'imgs.json'))
OUT='/home/user/clients/'
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow:ital,wght@0,700;1,700&family=Poppins:wght@400;500;600;700&display=swap">'
CSS='''
.is-page{--bg:#EBEAEB;--ink:#0C090D;--gray:#635D5C;--gold:#F3BE53;--line:#D6D3D6;background:var(--bg);color:var(--ink);font-family:'Poppins',-apple-system,system-ui,sans-serif;-webkit-font-smoothing:antialiased;width:100%}
.is-page *{box-sizing:border-box;margin:0;padding:0}
.is-page .wrap{max-width:760px;margin:0 auto;padding:0 24px}
.is-page .bar{border-bottom:1px solid var(--line);background:rgba(235,234,235,.9)}
.is-page .bar .wrap{display:flex;justify-content:center;align-items:center;height:72px}
.is-page .logo{height:28px;width:auto;display:block}
.is-page .hero{padding:64px 0 34px;text-align:center}
.is-page .pill{display:inline-block;background:var(--ink);color:var(--gold);border-radius:999px;padding:7px 16px;font-size:12px;font-weight:700;letter-spacing:.16em;text-transform:uppercase}
.is-page h1{font-family:'Barlow',sans-serif;font-weight:700;font-size:clamp(40px,5.4vw,60px);line-height:1.04;letter-spacing:-.025em;margin-top:18px}
.is-page h1 em{font-style:italic;color:var(--gold)}
.is-page .sub{font-size:18px;color:var(--gray);margin-top:16px}
.is-page .note{max-width:600px;margin:22px auto 0;background:#fff;border:1px solid var(--line);border-radius:20px;padding:18px 22px;font-size:15.5px;line-height:1.6;color:#3a3536;box-shadow:0 20px 50px -34px rgba(12,9,13,.25)}
.is-page .note b{color:var(--ink)}
.is-page .after{padding:14px 0 64px;text-align:center;color:var(--gray);font-size:13.5px}
.is-page footer{border-top:1px solid var(--line);padding:34px 0 46px;text-align:center}
.is-page footer nav{display:flex;justify-content:center;gap:18px;font-size:14px}
.is-page footer nav a{color:var(--ink);text-decoration:none}
.is-page footer p{color:var(--gray);font-size:13px;margin-top:12px}
@media(max-width:620px){.is-page .hero{padding:44px 0 26px}.is-page .sub{font-size:16px}}
'''
# styles GoHighLevel's own form on this page (anything outside .is-page)
FORMCSS='''
/* ===== Styles your GoHighLevel form on this page to match the design ===== */
form:not(.is-page *){max-width:640px;margin:0 auto!important;background:#fff!important;border:1px solid #D6D3D6!important;border-radius:28px!important;padding:34px 34px 30px!important;box-shadow:0 30px 70px -40px rgba(12,9,13,.3)!important;font-family:'Poppins',sans-serif!important}
form:not(.is-page *) label,form:not(.is-page *) p,form:not(.is-page *) span,form:not(.is-page *) div{font-family:'Poppins',sans-serif!important}
form:not(.is-page *) label{font-size:14px!important;font-weight:600!important;color:#0C090D!important}
form:not(.is-page *) h1,form:not(.is-page *) h2,form:not(.is-page *) h3,form:not(.is-page *) h4,form:not(.is-page *) strong,form:not(.is-page *) b{font-family:'Barlow',sans-serif!important;font-weight:700!important;color:#0C090D!important;letter-spacing:-.01em}
form:not(.is-page *) strong,form:not(.is-page *) b{font-size:18px!important;line-height:1.3}
form:not(.is-page *) input:not([type=checkbox]):not([type=radio]):not([type=submit]),form:not(.is-page *) select{font-family:'Poppins',sans-serif!important;font-size:16px!important;color:#0C090D!important;background:#F7F6F7!important;border:1px solid #D6D3D6!important;border-radius:999px!important;padding:13px 20px!important;box-shadow:none!important;height:auto!important;width:100%!important;box-sizing:border-box!important}
form:not(.is-page *) textarea{font-family:'Poppins',sans-serif!important;font-size:16px!important;color:#0C090D!important;background:#F7F6F7!important;border:1px solid #D6D3D6!important;border-radius:18px!important;padding:14px 20px!important;width:100%!important;box-sizing:border-box!important;min-height:110px}
form:not(.is-page *) input:focus,form:not(.is-page *) select:focus,form:not(.is-page *) textarea:focus{outline:2px solid #F3BE53!important;border-color:#F3BE53!important;background:#fff!important}
form:not(.is-page *) ::placeholder{color:#9B9597!important}
form:not(.is-page *) button[type="submit"],form:not(.is-page *) input[type="submit"]{width:100%!important;box-sizing:border-box!important}
form:not(.is-page *) button,form:not(.is-page *) input[type="submit"]{font-family:'Poppins',sans-serif!important;font-weight:600!important;font-size:17px!important;letter-spacing:0!important;text-transform:none!important;color:#0C090D!important;background:#F3BE53!important;border:0!important;border-radius:999px!important;padding:17px 20px!important;box-shadow:0 10px 24px -12px rgba(243,190,83,.7)!important;transition:transform .3s cubic-bezier(.22,1,.36,1),box-shadow .3s,background .2s!important}
form:not(.is-page *) button *{font-family:'Poppins',sans-serif!important;font-weight:600!important;color:#0C090D!important}
form:not(.is-page *) button:hover,form:not(.is-page *) input[type="submit"]:hover{background:#E5A930!important;transform:translateY(-2px)!important}
form:not(.is-page *) a{color:#0C090D!important;font-weight:600}
@media(max-width:620px){form:not(.is-page *){padding:24px 18px 22px!important;border-radius:22px!important;margin:0 12px!important}}
'''
LOGO='<script>(function(){var L='+json.dumps(IMGS['logo'])+';document.querySelectorAll(".is-page img[data-is=logo]").forEach(function(i){if(!i.getAttribute("src"))i.src=L;});})();</script>'
part1=('<!-- Client Profile page, PART 1 (goes ABOVE the Form). Paste this whole block into one Code element. -->\n'+FONTS+'\n<style>'+CSS+FORMCSS+'</style>\n'
 '<div class="is-page">\n<header class="bar"><div class="wrap"><img class="logo" src="https://assets.cdn.filesafe.space/8oMxiaPjZindCweKufNj/media/6a9e30c24ea183e872a45089.png" alt="Identity Shift"></div></header>\n'
 '<section class="hero"><div class="wrap"><span class="pill">Client Profile</span>'
 '<h1>Welcome To <em>Identity&nbsp;Shift&trade;!</em></h1>'
 '<p class="sub">Fill this out so we can provide you the best experience possible.</p>'
 '<p class="note"><b>Thanks for being a valued client.</b> We love taking great care of our people. Help us help you by filling out this short Client Profile.</p>'
 '</div></section>\n</div>\n'+LOGO+'\n')
part2=('<!-- Client Profile page, PART 2 (goes BELOW the Form). Paste this whole block into one Code element. -->\n<div class="is-page">\n'
 '<section class="after"></section>\n'
 '<footer><div class="wrap"><nav><a href="https://chrisconder.com/privacy">Privacy Policy</a><a href="https://chrisconder.com/terms">Terms</a></nav>'
 '<p>&copy; Conder Creations LLC. All rights reserved.</p></div></footer>\n</div>\n')
open(OUT+'client-part1.html','w').write(part1);open(OUT+'client-part2.html','w').write(part2)
# preview with a stand-in form shaped like yours
def sec(t): return '<p style="margin:22px 0 4px"><b>'+t+'</b></p>'
def fld(l,ph,area=False,half=False):
    ctl=('<textarea placeholder="'+ph+'"></textarea>' if area else '<input type="text" placeholder="'+ph+'">')
    return '<div style="margin-top:12px'+(';flex:1' if half else '')+'"><label>'+l+'</label><div style="margin-top:6px">'+ctl+'</div></div>'
row=lambda a,b:'<div style="display:flex;gap:14px">'+a+b+'</div>'
form=('<form onsubmit="return false">'+sec('We may check in occasionally to make sure you&rsquo;re supported &amp; happy.')+fld('Full Name *','Full Name')+fld('Email *','Email')+fld('Phone *','Phone')
 +sec('We may send client appreciation gifts.')+fld('Address *','Search address')+fld('Street Address','Enter your full address')
 +row(fld('Country','Enter your country',half=True),fld('City','Enter your city',half=True))+row(fld('State','Enter your state',half=True),fld('Postal Code','ZIP or postal code',half=True))
 +sec('We may send out birthday messages and community posts.')+fld('Date of birth *','DD / MM / YYYY')
 +sec('We may shout you out on social media for your progress &amp; results.')+fld('What are your social media handles?','Type your answer here...',area=True)
 +sec('We will build and improve this with and for you as we go.')+fld('What would make this experience feel like a 10/10 for you? *','Type your answer here...',area=True)
 +'<div style="margin-top:22px"><button type="submit">Submit</button></div><p style="text-align:center;margin-top:12px;font-size:12.5px;color:#635D5C">Preview stand-in. In GoHighLevel this is your Client Profile form.</p></form>')
prev=('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Client Profile</title><style>html,body{margin:0;padding:0;background:#EBEAEB}</style></head><body>\n'
 +part1+'<div style="background:#EBEAEB">'+form+'</div>\n'+part2+'</body></html>\n')
open(OUT+'preview.html','w').write(prev);print('ok',len(part1)//1024,'KB')
