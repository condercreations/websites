(function () {
  /* ===== SETTINGS ===== */
  var SESSION = { weekday: 2, hour: 19, minute: 0, timeZone: 'America/Chicago', minutes: 75 }; // weekday: 0=Sun 1=Mon 2=Tue 3=Wed 4=Thu 5=Fri 6=Sat. Tuesday 7:00 PM Central, 75 min
  var TITLE = 'Identity Shift Masterclass';
  /* ==================== */
  var DAYNAME = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'][SESSION.weekday];
  if (window.__isPage) return; // this script is pasted in more than one block: run it once
  window.__isPage = true;
  var Q = function (s) { return document.querySelectorAll('.is-page ' + s); };

  // ---- next session: next weekday + time in Central, rolls over when it starts
  var fmt = new Intl.DateTimeFormat('en-US', { timeZone: SESSION.timeZone, year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric', hourCycle: 'h23', weekday: 'short' });
  function parts(t) { var o = {}; fmt.formatToParts(new Date(t)).forEach(function (p) { o[p.type] = p.value; }); return o; }
  function wallToUtc(y, mo, d, h, mi) {
    var target = Date.UTC(y, mo, d, h, mi), guess = target;
    for (var i = 0; i < 3; i++) { var p = parts(guess); guess += target - Date.UTC(+p.year, +p.month - 1, +p.day, +p.hour % 24, +p.minute, +p.second); }
    return guess;
  }
  function nextSession() {
    var now = Date.now(), p = parts(now);
    var wd = { Sun: 0, Mon: 1, Tue: 2, Wed: 3, Thu: 4, Fri: 5, Sat: 6 }[p.weekday];
    var add = (SESSION.weekday - wd + 7) % 7;
    var t = wallToUtc(+p.year, +p.month - 1, +p.day + add, SESSION.hour, SESSION.minute);
    var today = add === 0 && t > now;
    if (t <= now) t = wallToUtc(+p.year, +p.month - 1, +p.day + add + 7, SESSION.hour, SESSION.minute);
    return { start: t, today: today };
  }
  var s = nextSession();
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };

  // ---- show the day and time in the VIEWER's own time zone (Sydney sees Wednesday 12:00 PM AEDT, Chicago sees Tuesday 7:00 PM CT)
  function zoneName(t) {
    // Prefer a name people recognize (CT, ET, AEDT, GMT...). Phones set to a non-US language often return
    // "GMT-6" for Central time, which reads like a different time, so try US English first, then the phone's
    // own language, and fall back to "your time" rather than ever showing a raw "GMT-6" style offset.
    function nm(loc) { var n = ''; try { (new Intl.DateTimeFormat(loc, { timeZoneName: 'short' })).formatToParts(new Date(t)).forEach(function (p) { if (p.type === 'timeZoneName') n = p.value; }); } catch (x) {} return n; }
    var raw = /^(GMT|UTC)[+-]/;
    var n = nm('en-US');
    if (!n || raw.test(n)) { var n2 = nm(navigator.language || 'en-US'); if (n2 && !raw.test(n2)) n = n2; }
    if (/^[ECMP][SD]T$/.test(n)) n = n.charAt(0) + 'T'; // US zones: CST/CDT -> CT, EST/EDT -> ET ...
    if (/^(AK|H)[SD]T$/.test(n)) n = n.replace(/[SD]T$/, 'T');
    if (!n || raw.test(n)) n = 'your time';
    return n;
  }
  function local(t) {
    var d = new Date(t);
    var time = d.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' });
    var day = d.toLocaleDateString('en-US', { weekday: 'long' });
    var today = d.toDateString() === new Date().toDateString();
    return { time: time + ' ' + zoneName(t), day: day, today: today };
  }
  // wrap the fixed "Tuesday at 7:00 PM CT" / "7:00 PM CT" text so it can be localized
  function markTimes() {
    var root = document.querySelectorAll('.is-page');
    for (var r = 0; r < root.length; r++) {
      var w = document.createTreeWalker(root[r], NodeFilter.SHOW_TEXT, null), nodes = [], n;
      while ((n = w.nextNode())) if (/7:00 PM CT/.test(n.nodeValue) && !(n.parentNode && n.parentNode.getAttribute && n.parentNode.getAttribute('data-when'))) nodes.push(n);
      nodes.forEach(function (node) {
        var html = node.nodeValue.replace(/&/g, '&amp;').replace(/</g, '&lt;')
          .replace(/Tuesday at 7:00 PM CT/g, '<span data-when="day">Tuesday</span> at <span data-when="time">7:00 PM CT</span>')
          .replace(/(^|[^>])7:00 PM CT/g, '$1<span data-when="time">7:00 PM CT</span>');
        var tmp = document.createElement('span'); tmp.innerHTML = html;
        var frag = document.createDocumentFragment(); while (tmp.firstChild) frag.appendChild(tmp.firstChild);
        node.parentNode.replaceChild(frag, node);
      });
    }
  }

  function calendar() {
    var g = document.getElementById('is-gcal'); if (!g) return;
    var end = s.start + SESSION.minutes * 60000, det = 'Live online. Your access link arrives by email.';
    var z = function (t) { return new Date(t).toISOString().replace(/[-:]/g, '').replace(/\.\d{3}/, ''); };
    g.href = 'https://calendar.google.com/calendar/render?action=TEMPLATE&text=' + encodeURIComponent(TITLE) + '&dates=' + z(s.start) + '/' + z(end) + '&details=' + encodeURIComponent(det);
    var o = document.getElementById('is-ocal');
    if (o) o.href = 'https://outlook.live.com/calendar/0/deeplink/compose?subject=' + encodeURIComponent(TITLE) + '&startdt=' + new Date(s.start).toISOString() + '&enddt=' + new Date(end).toISOString() + '&body=' + encodeURIComponent(det);
    var a = document.getElementById('is-ical');
    if (a) a.href = 'data:text/calendar;charset=utf-8,' + encodeURIComponent(['BEGIN:VCALENDAR', 'VERSION:2.0', 'BEGIN:VEVENT', 'DTSTART:' + z(s.start), 'DTEND:' + z(end), 'SUMMARY:' + TITLE, 'DESCRIPTION:' + det, 'END:VEVENT', 'END:VCALENDAR'].join('\r\n'));
  }

  // ---- runs every second: countdown, day labels, calendar links (works for blocks added later too)
  function tick() {
    if (Date.now() >= s.start) s = nextSession();
    var x = Math.max(0, Math.floor((s.start - Date.now()) / 1000));
    var v = { d: pad(Math.floor(x / 86400)), h: pad(Math.floor(x % 86400 / 3600)), m: pad(Math.floor(x % 3600 / 60)), s: pad(x % 60) };
    Q('[data-cd]').forEach(function (e) { var t = v[e.getAttribute('data-cd')]; if (e.textContent !== t) e.textContent = t; });
    markTimes();
    var L = local(s.start);
    var label = L.today ? 'Live Today' : 'Live ' + L.day, day = L.today ? 'Today' : L.day;
    Q('[data-when="label"]').forEach(function (e) { if (e.textContent !== label) e.textContent = label; });
    Q('[data-when="day"]').forEach(function (e) { if (e.textContent !== day) e.textContent = day; });
    Q('[data-when="time"]').forEach(function (e) { if (e.textContent !== L.time) e.textContent = L.time; });
    calendar();
  }

  // ---- runs a few times while the page finishes loading: images, reveal, stat count-up, links
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }) : null;
  var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function spacer() {
    var bar = document.querySelector('.is-page .bar'), sp = document.querySelector('.is-page .bar-spacer');
    if (bar && sp) sp.style.height = bar.offsetHeight + 'px';
  }
  window.addEventListener('resize', spacer);
  function scan() {
    spacer();
    var IMG = window.IS_IMG || {};
    Q('img[data-is]').forEach(function (i) { var k = i.getAttribute('data-is'); if (IMG[k] && !i.getAttribute('src')) i.src = IMG[k]; });
    Q('.sr:not(.sr-on)').forEach(function (e) {
      if (!io || still) return;
      if (e.getBoundingClientRect().top < window.innerHeight * 0.9) { e.classList.add('sr-on', 'in'); return; }
      e.classList.add('sr-on'); io.observe(e);
    });
    Q('.stat b:not([data-done])').forEach(function (b) {
      b.setAttribute('data-done', '1');
      var m = b.textContent.match(/^(\D*?)(\d[\d,]*\.?\d*)(.*)$/);
      if (!m || still || !io) return;
      var pre = m[1], end = parseFloat(m[2].replace(/,/g, '')), post = m[3];
      b.textContent = pre + '0' + post;
      var o2 = new IntersectionObserver(function (es) {
        if (!es[0].isIntersecting) return; o2.disconnect();
        var t0 = performance.now();
        (function step(now) { var k = Math.min(1, (now - t0) / 1600), e = 1 - Math.pow(1 - k, 3); b.textContent = pre + Math.round(end * e) + post; if (k < 1) requestAnimationFrame(step); })(t0);
      }, { threshold: 0.6 });
      o2.observe(b);
    });
    Q('a[href^="#"]:not([data-jump])').forEach(function (a) {
      a.setAttribute('data-jump', '1');
      a.addEventListener('click', function (e) {
        var id = a.getAttribute('href').slice(1), t = id && document.getElementById(id);
        if (!t) return;
        e.preventDefault();
        var card = t.querySelector('.seat'); if (card) t = card; // land on the offer card itself, not the space above it
        var bar = document.querySelector('.is-page .bar'), pin = bar && /fixed|sticky/.test(getComputedStyle(bar).position), off = (pin ? bar.getBoundingClientRect().height : 0) + 20;
        var shift = 0; try { var m = new DOMMatrix(getComputedStyle(t).transform); shift = m.m42 || 0; } catch (x) {} // ignore the fade-in slide
        window.scrollTo({ top: t.getBoundingClientRect().top - shift + window.scrollY - off, behavior: still ? 'auto' : 'smooth' });
      });
    });
    onScroll();
  }

  // ---- progress line under the bar + timeline fill
  function onScroll() {
    var h = document.documentElement, max = h.scrollHeight - h.clientHeight;
    var bar = document.querySelector('.is-page .bar-line i');
    if (bar) bar.style.width = (max > 0 ? window.scrollY / max * 100 : 0) + '%';
    var pe = document.querySelector('.is-page .parts'); if (!pe) return;
    var r = pe.getBoundingClientRect(), vh = window.innerHeight;
    var fill = pe.querySelector('.parts-line i');
    if (fill) fill.style.height = Math.max(0, Math.min(1, (vh * 0.6 - r.top) / r.height)) * 100 + '%';
    pe.querySelectorAll('.part').forEach(function (el) { el.classList.toggle('lit', el.getBoundingClientRect().top + 34 < vh * 0.6); });
  }

  window.addEventListener('scroll', onScroll, { passive: true });
  tick(); setInterval(tick, 1000);
  scan();
  document.addEventListener('DOMContentLoaded', scan);
  window.addEventListener('load', scan);
  [800, 2000, 4000].forEach(function (ms) { setTimeout(scan, ms); });
})();
