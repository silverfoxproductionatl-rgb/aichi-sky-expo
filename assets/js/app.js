/* Aichi Sky Expo — shared interactions (Silver Fox Production ATL, Inc. common card UX) */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const root = document.documentElement;
  const nav = $('.nav');

  /* hide images that fail to load (keeps the brand gradient behind them) */
  const hideBroken = i => i.addEventListener('error', () => i.classList.add('broken'), { once: true });
  $$('img').forEach(i => { hideBroken(i); if (i.complete && !i.naturalWidth && i.src) i.classList.add('broken'); });

  /* nav height -> CSS var (keeps hero/top content clear of the fixed menu) */
  const setNavH = () => root.style.setProperty('--nav-h', nav.offsetHeight + 'px');
  setNavH(); addEventListener('resize', setNavH);

  /* burger */
  const burger = $('.burger');
  burger.addEventListener('click', () => {
    const open = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open);
  });
  $$('.menu a').forEach(a => a.addEventListener('click', () => { nav.classList.remove('open'); burger.setAttribute('aria-expanded', false); }));

  /* plane progress + to-top */
  const flight = $('.flight'), totop = $('.totop');
  const onScroll = () => {
    const max = document.documentElement.scrollHeight - innerHeight;
    flight.style.setProperty('--p', (max > 0 ? scrollY / max * 100 : 0) + '%');
    totop.classList.toggle('show', scrollY > innerHeight * .8);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  totop.addEventListener('click', () => {
    totop.classList.add('go');
    scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
    setTimeout(() => totop.classList.remove('go'), 900);
  });

  /* reveal + split-flap counters + board + stamp */
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (!e.isIntersecting) return;
    const t = e.target; t.classList.add('on'); io.unobserve(t);
    if (t.matches('.flapnum')) runFlap(t);
  }), { threshold: .15 });
  $$('.rv,.board,.pass,.flapnum').forEach(el => io.observe(el));
  $$('.grid').forEach(g => [...g.children].forEach((c, i) => c.style.setProperty('--i', i % 8)));

  function runFlap(el) {
    const target = el.dataset.v; // e.g. "50,000"
    el.innerHTML = [...target].map(ch => /\d/.test(ch) ? '<b>0</b>' : `<b class="sep">${ch}</b>`).join('');
    if (reduce) { el.innerHTML = [...target].map(ch => /\d/.test(ch) ? `<b>${ch}</b>` : `<b class="sep">${ch}</b>`).join(''); return; }
    const cells = $$('b', el), digits = [...target];
    cells.forEach((b, i) => {
      if (b.classList.contains('sep')) return;
      const goal = +digits[i]; let n = 0, spins = 6 + i * 2;
      const tick = () => {
        n++; b.classList.remove('flip'); void b.offsetWidth; b.classList.add('flip');
        b.textContent = n >= spins ? goal : (Math.random() * 10 | 0);
        if (n < spins) setTimeout(tick, 70);
      };
      setTimeout(tick, i * 40);
    });
  }

  /* departure board status from dates */
  const now = new Date(); const today = new Date(now.getFullYear(), now.getMonth(), now.getDate());
  const clock = $('.board-top time');
  if (clock) { const f = () => clock.textContent = new Date().toLocaleTimeString(root.lang === 'ja' ? 'ja-JP' : 'en-US', { hour: '2-digit', minute: '2-digit' }); f(); setInterval(f, 30000); }
  let nextMarked = false;
  $$('.board li').forEach((li, i) => {
    li.style.setProperty('--i', i);
    const [s, e] = [li.dataset.s, li.dataset.e].map(d => { const [y, m, dd] = d.split('-').map(Number); return new Date(y, m - 1, dd); });
    const st = $('.st', li); const L = root.lang === 'ja' ? { now: '開催中', next: '次回', sch: '予定', done: '終了' } : { now: 'NOW ON', next: 'NEXT', sch: 'SCHEDULED', done: 'ENDED' };
    if (today >= s && today <= e) { st.className = 'st now'; st.textContent = L.now; }
    else if (today > e) { st.className = 'st sch'; st.textContent = L.done; }
    else if (!nextMarked) { st.className = 'st next'; st.textContent = L.next; nextMarked = true; }
    else { st.className = 'st sch'; st.textContent = L.sch; }
  });

  /* card tilt (fine pointers only) */
  if (matchMedia('(hover:hover) and (pointer:fine)').matches && !reduce) {
    $$('.card').forEach(c => c.addEventListener('mousemove', e => {
      const r = c.getBoundingClientRect(); c.style.setProperty('--tilt', ((e.clientX - r.left) / r.width - .5) * 2.4 + 'deg');
    }));
  }

  /* YouTube: plays muted alongside the vertical film once the section is on screen; captions forced off */
  const ytLoad = (p, sound) => {
    if (p.querySelector('iframe')) return;
    const id = p.dataset.yt, f = document.createElement('iframe');
    f.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1&mute=${sound ? 0 : 1}&loop=1&playlist=${id}&rel=0&playsinline=1&cc_load_policy=0&iv_load_policy=3&enablejsapi=1&origin=${encodeURIComponent(location.origin)}`;
    f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true;
    f.title = p.querySelector('.play').getAttribute('aria-label');
    const noCC = () => ['unloadModule', 'setOption'].forEach((fn, k) => f.contentWindow?.postMessage(JSON.stringify({ event: 'command', func: fn, args: k ? ['captions', 'track', {}] : ['captions'] }), '*'));
    f.addEventListener('load', () => { f.contentWindow.postMessage(JSON.stringify({ event: 'listening' }), '*'); [500, 1500, 3000, 6000].forEach(ms => setTimeout(noCC, ms)); });
    addEventListener('message', ev => { if (ev.source === f.contentWindow && /onStateChange|infoDelivery/.test(ev.data)) noCC(); });
    p.innerHTML = ''; p.appendChild(f);
  };
  $$('.player').forEach(p => {
    $('.play', p).addEventListener('click', () => ytLoad(p, true));
    if (!reduce && !p.hasAttribute('data-noauto')) new IntersectionObserver((es, o) => { if (es[0].isIntersecting) { ytLoad(p, false); o.disconnect(); } }, { threshold: .4 }).observe(p);
  });

  /* events page: status, now/next, filters */
  const evgrid = $('.evgrid');
  if (evgrid) {
    const cards = $$('.evcard', evgrid), D = s => { const [y, m, d] = s.split('-').map(Number); return new Date(y, m - 1, d); };
    const t0 = new Date(); t0.setHours(0, 0, 0, 0);
    cards.forEach(c => {
      const s = D(c.dataset.s), en = D(c.dataset.e), st = $('.evst', c);
      if (t0 >= s && t0 <= en) { c.dataset.st = 'now'; st.className = 'evst now'; st.textContent = '開催中'; }
      else if (t0 > en) { c.dataset.st = 'end'; st.className = 'evst end'; st.textContent = '終了'; c.classList.add('ended'); }
      else if ((s - t0) / 864e5 <= 14) { c.dataset.st = 'soon'; st.className = 'evst soon'; st.textContent = 'まもなく'; }
    });
    const nowC = cards.filter(c => c.dataset.st === 'now'), next = cards.find(c => D(c.dataset.s) > t0);
    const box = $('#evnow');
    if (box && (nowC.length || next)) {
      box.hidden = false;
      const h = c => $('h3', c).textContent;
      if (nowC.length) { $('.l h2', box).textContent = h(nowC[0]); $('.l p', box).textContent = $('.evinfo p', nowC[0]).textContent + (nowC.length > 1 ? `　ほか${nowC.length - 1}件` : ''); }
      else { $('.l .lbl', box).textContent = 'COMING UP'; $('.l h2', box).textContent = next ? h(next) : ''; }
      if (next) { $('.r strong', box).textContent = h(next); const days = Math.round((D(next.dataset.s) - t0) / 864e5); $('.r .cd', box).innerHTML = `あと${days}<small>日</small>`; }
      box.style.cursor = 'pointer'; box.addEventListener('click', () => (nowC[0] || next).click());
    }
    let fc = '', fm = '';
    const past = $('#showpast'), count = $('.evcount'), empty = $('.evempty');
    const apply = () => {
      let n = 0;
      cards.forEach(c => { const ok = (!fc || c.dataset.cat === fc) && (!fm || c.dataset.ym === fm) && (past.checked || c.dataset.st !== 'end'); c.hidden = !ok; if (ok) n++; });
      count.textContent = `${n}件のイベント`; empty.hidden = n > 0;
    };
    $$('.chip').forEach(b => b.addEventListener('click', () => { $$('.chip').forEach(x => x.classList.toggle('on', x === b)); fc = b.dataset.cat; apply(); }));
    $$('.mo').forEach(b => b.addEventListener('click', () => { $$('.mo').forEach(x => x.classList.toggle('on', x === b)); fm = b.dataset.ym; apply(); }));
    past.addEventListener('change', apply); apply();
  }

  /* tabs (access) */
  $$('.tabs').forEach(tb => {
    const btns = $$('[role=tab]', tb);
    const sel = b => { btns.forEach(x => { const on = x === b; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; $('#' + x.getAttribute('aria-controls')).hidden = !on; }); };
    btns.forEach((b, i) => {
      b.addEventListener('click', () => sel(b));
      b.addEventListener('keydown', ev => { const d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0; if (d) { ev.preventDefault(); const n = btns[(i + d + btns.length) % btns.length]; sel(n); n.focus(); } });
      if (i) b.tabIndex = -1;
    });
  });

  /* ====================== CARD MODAL ====================== */
  const M = $('#mdl'), stage = $('.mdl-stage', M), bg = $('.mdl-bg', M);
  const prevB = $('.arr.prev', M), nextB = $('.arr.next', M), dots = $('.dots', M);
  let group = [], idx = 0, lastCard = null, savedY = 0, card = null, busy = false;

  $$('.card[data-g]').forEach(c => c.addEventListener('click', () => open(c)));

  function open(c) {
    lastCard = c; group = $$(`.card[data-g="${c.dataset.g}"]`).filter(x => !x.hidden); idx = group.indexOf(c);
    savedY = scrollY;
    root.classList.add('lock');
    document.body.style.position = 'fixed'; document.body.style.top = -savedY + 'px'; document.body.style.width = '100%';
    M.hidden = false; M.classList.remove('closing');
    const multi = group.length > 1;
    prevB.hidden = nextB.hidden = !multi; dots.hidden = !multi;
    dots.innerHTML = multi ? group.map(() => '<i></i>').join('') : '';
    render(0);
  }
  function close() {
    if (M.hidden || M.classList.contains('closing')) return;
    M.classList.add('closing');
    $$('video', M).forEach(v => v.pause());
    setTimeout(() => {
      M.hidden = true; M.classList.remove('closing'); stage.querySelector('.mdl-card')?.remove(); card = null;
      root.classList.remove('lock'); document.body.style.position = document.body.style.top = document.body.style.width = '';
      scrollTo({ top: savedY, behavior: 'instant' });
      lastCard?.focus({ preventScroll: true });
    }, reduce ? 0 : 200);
  }
  const X = '<svg viewBox="0 0 24 24" fill="none" stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>';
  function build(c) {
    const d = $('.card-detail', c); const el = document.createElement('div');
    el.className = 'mdl-card'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-modal', 'true');
    el.setAttribute('aria-label', d.dataset.title || '');
    const media = d.querySelector('[data-media]');
    el.innerHTML = `<div class="mdl-media"><span class="handle" aria-hidden="true"></span>${media ? media.innerHTML : ''}<button class="x" type="button" aria-label="${root.lang === 'ja' ? '閉じる' : 'Close'}">${X}</button></div><div class="mdl-body">${d.querySelector('[data-body]').innerHTML}</div>`;
    $$('img', el).forEach(i => { i.draggable = false; i.loading = 'eager'; hideBroken(i); });
    $('.x', el).addEventListener('click', close);
    bind(el); return el;
  }
  function render(dir) {
    const old = card; card = build(group[idx]); stage.appendChild(card);
    $$('i', dots).forEach((d, i) => d.classList.toggle('on', i === idx));
    if (old) {
      if (reduce) old.remove();
      else {
        card.style.animation = 'none';
        card.animate([{ transform: `translateX(${dir * 110}%)` }, { transform: 'none' }], { duration: 340, easing: 'cubic-bezier(.34,1.3,.64,1)' });
        const a = old.animate([{ transform: old.style.transform || 'none' }, { transform: `translateX(${-dir * 110}%)`, opacity: .4 }], { duration: 300, easing: 'ease-in' });
        a.onfinish = () => old.remove();
      }
    }
    setTimeout(() => $('.x', card)?.focus({ preventScroll: true }), 30);
  }
  function go(dir) {
    if (group.length < 2 || busy) return;
    busy = true; setTimeout(() => busy = false, 320);
    $$('video', card).forEach(v => v.pause());
    idx = (idx + dir + group.length) % group.length; render(dir);
  }
  prevB.addEventListener('click', () => go(-1));
  nextB.addEventListener('click', () => go(1));
  bg.addEventListener('click', close);
  stage.addEventListener('click', e => { if (e.target === stage) close(); });
  M.addEventListener('click', e => { if (e.target === M) close(); });
  addEventListener('keydown', e => {
    if (M.hidden) return;
    if (e.key === 'Escape') close();
    else if (e.key === 'ArrowRight') go(1);
    else if (e.key === 'ArrowLeft') go(-1);
    else if (e.key === 'Tab') { // focus trap
      const f = $$('button:not([hidden]),a[href],iframe,video[controls]', M).filter(x => x.offsetParent !== null);
      if (!f.length) return; const a = f[0], z = f[f.length - 1];
      if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); }
      else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); }
    }
  });
  /* trackpad horizontal swipe */
  let wx = 0, wt = 0;
  M.addEventListener('wheel', e => {
    if (Math.abs(e.deltaX) <= Math.abs(e.deltaY)) return;
    e.preventDefault(); wx += e.deltaX;
    if (Date.now() - wt > 600 && Math.abs(wx) > 70) { go(wx > 0 ? 1 : -1); wx = 0; wt = Date.now(); }
    clearTimeout(M._wt); M._wt = setTimeout(() => wx = 0, 160);
  }, { passive: false });

  /* drag: mouse (pointer) + touch, horizontal = switch, touch-down = close */
  function bind(el) {
    const body = () => $('.mdl-body', el);
    let sx = 0, sy = 0, dx = 0, dy = 0, axis = null, active = false, t0 = 0;
    const skip = t => t.closest('a,button,input,textarea,select,iframe,video');
    const start = (x, y, t) => { if (skip(t)) return false; sx = x; sy = y; dx = dy = 0; axis = null; active = true; t0 = Date.now(); return true; };
    const move = (x, y, isTouch, ev) => {
      if (!active) return;
      dx = x - sx; dy = y - sy;
      if (!axis && Math.hypot(dx, dy) > 8) {
        if (Math.abs(dx) > Math.abs(dy) * 1.2) axis = 'x';
        else if (isTouch && dy > 0 && body().scrollTop <= 0) axis = 'y';
        else { active = false; return; }
        el.classList.add('dragging'); getSelection()?.removeAllRanges();
      }
      if (!axis) return;
      ev.cancelable && ev.preventDefault();
      if (axis === 'x') el.style.transform = `translateX(${group.length > 1 ? dx : dx * .25}px) rotate(${dx / 60}deg)`;
      else { el.style.transform = `translateY(${Math.max(0, dy)}px)`; bg.style.opacity = Math.max(.2, 1 - dy / 500); }
    };
    const end = () => {
      if (!active) return; active = false; el.classList.remove('dragging');
      const v = Math.abs(axis === 'x' ? dx : dy) / Math.max(1, Date.now() - t0);
      if (axis === 'x' && group.length > 1 && (Math.abs(dx) > 70 || v > .5)) { go(dx < 0 ? 1 : -1); return; }
      if (axis === 'y' && (dy > 110 || v > .6)) { el.style.transition = 'transform .2s ease-in'; el.style.transform = `translateY(110%)`; close(); setTimeout(() => bg.style.opacity = '', 260); return; }
      el.style.transition = 'transform .35s cubic-bezier(.34,1.56,.64,1)'; el.style.transform = ''; bg.style.opacity = '';
      setTimeout(() => el.style.transition = '', 360);
    };
    el.addEventListener('mousedown', e => { if (e.button !== 0) return; if (start(e.clientX, e.clientY, e.target)) {
      const mm = ev => move(ev.clientX, ev.clientY, false, ev);
      const mu = () => { end(); removeEventListener('mousemove', mm); removeEventListener('mouseup', mu); };
      addEventListener('mousemove', mm); addEventListener('mouseup', mu);
    } });
    el.addEventListener('dragstart', e => e.preventDefault());
    el.addEventListener('touchstart', e => { if (e.touches.length === 1) start(e.touches[0].clientX, e.touches[0].clientY, e.target); }, { passive: true });
    el.addEventListener('touchmove', e => move(e.touches[0].clientX, e.touches[0].clientY, true, e), { passive: false });
    el.addEventListener('touchend', end); el.addEventListener('touchcancel', end);
    /* a click right after a drag shouldn't trigger links */
    el.addEventListener('click', e => { if (axis && Math.abs(dx) > 8) { e.preventDefault(); e.stopPropagation(); } }, true);
  }
})();
