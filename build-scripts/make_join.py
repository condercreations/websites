# /join: AEvent page tracking + branded "You're Being Redirected" screen that sends people to the Skool about page.
SP = '/tmp/claude-0/-home-user/6612cf9b-83e8-5d90-91d6-35c59c921b6a/scratchpad'
exec(open(SP + '/make_audit.py').read())
EXTRA = """
.jn{min-height:78vh;display:flex;align-items:center;justify-content:center;padding:60px 0!important}
.jn-card{max-width:560px;margin:0 auto;text-align:center;background:#fff;border:1px solid var(--line);border-radius:28px;padding:44px 34px 38px;box-shadow:0 30px 70px -40px rgba(12,9,13,.35)}
.jn-spin{width:58px;height:58px;margin:0 auto 22px;border-radius:50%;border:4px solid #EBEAEB;border-top-color:#F3BE53;animation:jnspin .9s linear infinite}
@keyframes jnspin{to{transform:rotate(360deg)}}
.jn-card h1{font-size:clamp(30px,4vw,40px);line-height:1.1}
.jn-card p{color:var(--muted);font-size:16.5px;line-height:1.6;margin-top:12px}
.jn-bar{height:8px;border-radius:999px;background:#EBEAEB;overflow:hidden;margin:26px auto 0;max-width:340px}
.jn-bar i{display:block;height:100%;width:0;background:linear-gradient(90deg,#F3BE53,#E5A930);border-radius:999px}
.jn-fb{margin-top:26px;opacity:0;visibility:hidden;transition:opacity .4s}
.jn-fb.on{opacity:1;visibility:visible}
.jn-fb small{display:block;color:var(--muted);font-size:14px;margin-bottom:12px}
.jn-fb .btn{color:#0C090D!important;min-width:260px}
@media(max-width:620px){.jn-card{padding:36px 20px 30px}.jn-fb .btn{min-width:0;width:100%}}
@media(prefers-reduced-motion:reduce){.jn-spin{animation-duration:2.4s}}
"""
body = '''<section class="jn">
  <div class="wrap">
    <div class="jn-card">
      <div class="jn-spin" aria-hidden="true"></div>
      <h1>You're Being <em>Redirected</em></h1>
      <p>Hang tight. We're taking you to Identity Shift&trade; so you can join.</p>
      <div class="jn-bar" aria-hidden="true"><i data-jn-bar></i></div>
      <div class="jn-fb" data-jn-fb><small>Not redirected automatically?</small><a class="btn btn-big" data-jn-link href="#">Click Here To Join</a></div>
    </div>
  </div>
</section>
'''
open(SRC + 'join.html', 'w').write(page("You're Being Redirected | Identity Shift&trade;", body, EXTRA))
print('ok')
