(() => {
  'use strict';
  // Research Collector v4. Reads only the links already rendered on the page, never fetches and
  // never turns the page. Two uses of the same code: the bookmarklet (keeps a list, Export CSV)
  // and the REngine extension (window.__rengineAuto: returns this page's rows, shows nothing).
  const key = 'research_collector_local_v2';
  const panelId = 'research-collector-panel-v2';
  const host_ = location.hostname.toLowerCase();
  const path = location.pathname;
  const params = new URLSearchParams(location.search);
  const clean = s => (s || '').replace(/\s+/g, ' ').trim();
  const auto = typeof window !== 'undefined' && window.__rengineAuto === true;
  // A CAPTCHA or block page is reported, never solved.
  const blocked = () => path.startsWith('/sorry')
    || !!document.querySelector('#captcha-form, #gs_captcha_ccl, #gs_captcha_f, #challenge-form, #px-captcha')
    || /unusual traffic|are you a robot|verify (that )?you are (a )?human|just a moment|access denied|content blocked|security check|performing security verification/i
      .test(document.title + ' ' + clean([...document.querySelectorAll('h1, h2')].slice(0, 2).map(h => h.textContent).join(' ')));
  const captchaFrame = () => !!document.querySelector('iframe[src*="recaptcha"], iframe[src*="hcaptcha"], iframe[src*="challenges.cloudflare.com"]');

  // Query every match, including inside open shadow roots (web-component sites).
  const deep = (selector, root = document, out = []) => {
    if (root.shadowRoot) deep(selector, root.shadowRoot, out);
    out.push(...root.querySelectorAll(selector));
    for (const el of root.querySelectorAll('*')) if (el.shadowRoot) deep(selector, el.shadowRoot, out);
    return out;
  };

  const sites = [
    { slug: 'scholar', platform: 'Google Scholar', on: /^scholar\.google\./.test(host_) && path === '/scholar', q: 'q', page: 'start', kind: 'scholar' },
    { slug: 'books', platform: 'Google Books', on: /^(www\.)?google\.[a-z.]+$/.test(host_) && path === '/search' && (params.get('tbm') === 'bks' || params.get('udm') === '36'), q: 'q', page: 'start', kind: 'google' },
    { slug: 'google', platform: 'Google', on: /^(www\.)?google\.[a-z.]+$/.test(host_) && path === '/search', q: 'q', page: 'start', kind: 'google' },
    { slug: 'github', platform: 'GitHub', on: host_ === 'github.com' && path === '/search', q: 'q', page: 'p', kind: 'github' },
    { slug: 'patents', platform: 'Google Patents', on: host_ === 'patents.google.com', q: 'q', page: 'page', kind: 'patents' },
    { slug: 'ieee', platform: 'IEEE Xplore', on: host_ === 'ieeexplore.ieee.org' && path.startsWith('/search/'), q: 'queryText', page: 'pageNumber', kind: 'links', link: /^https:\/\/ieeexplore\.ieee\.org\/(abstract\/)?document\/\d+\/?$/, card: 'xpl-results-item, .List-results-items, .result-item' },
    { slug: 'acm', platform: 'ACM Digital Library', on: host_ === 'dl.acm.org' && path.startsWith('/action/doSearch'), q: 'AllField', page: 'startPage', kind: 'links', link: /^https:\/\/dl\.acm\.org\/doi\/(abs\/|full\/)?10\.\d{4,}\/[^?#]+$/, card: 'li.search__item, .issue-item' },
    { slug: 'ssrn', platform: 'SSRN', on: /(^|\.)ssrn\.com$/.test(host_), q: 'txtKey_Words', page: 'npage', kind: 'links', link: /^https:\/\/(papers\.)?ssrn\.com\/.*abstract(_id)?=\d+/, card: '.paper-row, tr, li, article, .card' },
    { slug: 'researchgate', platform: 'ResearchGate', on: host_ === 'www.researchgate.net' && path.startsWith('/search'), q: 'q', page: 'page', kind: 'links', link: /^https:\/\/www\.researchgate\.net\/publication\/\d+_/, card: '.nova-legacy-v-publication-item, .nova-legacy-c-card, [itemtype*="ScholarlyArticle"], li' },
    { slug: 'youtube', platform: 'YouTube', on: host_ === 'www.youtube.com' && path === '/results', q: 'search_query', page: '', kind: 'links', link: /^https:\/\/www\.youtube\.com\/watch\?v=[\w-]{11}$/, card: 'ytd-video-renderer, yt-lockup-view-model' },
    { slug: 'x', platform: 'X', on: (host_ === 'x.com' || host_ === 'twitter.com') && path === '/search', q: 'q', page: '', kind: 'x' }
  ];
  const site = sites.find(s => s.on);
  // A page stopped by the person's own blocker is left alone.
  if (auto && /blocked by cold turkey/i.test(document.title)) return { filtered: true, rows: [], title: document.title };
  if (auto && blocked()) return { blocked: true, rows: [] };
  if (!site) {
    if (auto) return { blocked: false, unsupported: true, title: document.title, rows: [] };
    alert('Deschide o pagină de rezultate: Google (web sau Books), Scholar, GitHub, Google Patents, IEEE Xplore, ACM DL, SSRN, ResearchGate, YouTube sau X.');
    return;
  }
  if (site.slug === 'github' && params.has('type') && !['repositories', 'repos'].includes(params.get('type').toLowerCase())) {
    alert('În GitHub Search, selectează categoria Repositories.'); return;
  }

  let saved;
  try { saved = auto ? [] : JSON.parse(localStorage.getItem(key) || '[]'); if (!Array.isArray(saved)) throw Error('Format invalid'); }
  catch (e) { alert('Nu pot accesa lista locală: ' + e.message); return; }
  const by = new Map(saved.map(r => [r.url, r]));
  const origin = {
    platform: site.platform,
    query: params.get(site.q) || params.get('q') || params.get('term') || '',
    page_start: (site.page && params.get(site.page)) || (site.page === 'start' ? '0' : '1')
  };

  const safeURL = href => {
    if (!href) return '';
    try {
      let u = new URL(href, location.href);
      if (/^(?:(?:www|scholar)\.)?google\.[a-z.]+$/i.test(u.hostname)) {
        if (u.pathname === '/url') { const dest = u.searchParams.get('q') || u.searchParams.get('url'); if (!dest) return ''; u = new URL(dest); }
        else if (/^\/(?:search|scholar|scholar_url|preferences|sorry|images|advanced_search|imgres)(?:\/|$)/.test(u.pathname) || u.pathname === '/') return '';
      }
      if (!['http:', 'https:'].includes(u.protocol)) return '';
      u.hash = '';
      // No iteration over searchParams: in a Firefox content script it throws.
      if (/[?&]utm_/i.test(u.search)) u.search = u.search.slice(1).split('&').filter(p => !/^utm_/i.test(p)).join('&');
      if (u.hostname === 'www.youtube.com' && u.pathname === '/watch') u.search = '?v=' + u.searchParams.get('v');
      return u.href;
    } catch { return ''; }
  };
  let added = 0, found = 0;
  const onPage = new Set();
  const add = (title, href, pdf = '', info = '') => {
    const url = safeURL(href), pdf_url = safeURL(pdf);
    if (!title || !url) return;
    if (!onPage.has(url)) { onPage.add(url); found++; }
    const old = by.get(url);
    if (old) {
      old.pdf_url ||= pdf_url; old.info ||= info; old.origins ||= [];
      if (!old.origins.some(o => o.platform === origin.platform && o.query === origin.query && o.page_start === origin.page_start)) old.origins.push({ ...origin });
    } else {
      by.set(url, { title, url, pdf_url, info, first_seen: new Date().toISOString(), origins: [{ ...origin }] });
      added++;
    }
  };

  if (site.kind === 'scholar') {
    for (const r of document.querySelectorAll('.gs_r.gs_or, .gs_r.gs_scl')) {
      const h = r.querySelector('.gs_rt'); if (!h) continue;
      const copy = h.cloneNode(true); copy.querySelectorAll('.gs_ct1,.gs_ct2').forEach(x => x.remove());
      const main = h.querySelector('a[href]'); const pdf = r.querySelector('.gs_ggs a[href],.gs_ggsd a[href]');
      add(clean(copy.textContent), safeURL(main?.href) || safeURL(pdf?.href), pdf?.href, clean(r.querySelector('.gs_a')?.textContent));
    }
  } else if (site.kind === 'google') {
    for (const h of document.querySelectorAll('#rso h3, #search h3')) {
      const a = h.closest('a[href]') || h.parentElement?.querySelector('a[href]');
      if (!a || a.closest('#tads,#bottomads,#taw,[data-text-ad],[data-ad-client],[data-ad-slot]')) continue;
      add(clean(h.textContent), a.href);
    }
  } else if (site.kind === 'github') {
    const reserved = new Set(['search', 'topics', 'collections', 'marketplace', 'orgs', 'users', 'settings', 'features', 'sponsors', 'login', 'signup', 'account', 'notifications', 'explore', 'trending', 'about', 'site', 'pricing', 'apps', 'pulls', 'issues']);
    for (const a of document.querySelectorAll('[data-testid="results-list"] a[href], [data-testid="result-list"] a[href], .repo-list a[href], main .search-title a[href]')) {
      let u;
      try { u = new URL(a.getAttribute('href'), location.origin); } catch { continue; }
      if (u.origin !== location.origin || !/^\/[A-Za-z0-9-]+\/[A-Za-z0-9_.-]+\/?$/.test(u.pathname)) continue;
      const parts = u.pathname.split('/').filter(Boolean);
      if (reserved.has(parts[0].toLowerCase())) continue;
      const name = parts.join('/');
      // A repository title includes its owner/name, unlike links inside descriptions.
      if (clean(a.textContent).replace(/\s*\/\s*/g, '/').toLowerCase() !== name.toLowerCase()) continue;
      const card = a.closest('[data-testid="result"], li.repo-list-item, .repo-list-item, article') || a.closest('.search-title')?.parentElement;
      add(name, 'https://github.com/' + name.toLowerCase(), '', clean(card?.querySelector('[data-testid="result-description"], [data-testid="description"], p')?.textContent));
    }
  } else if (site.kind === 'patents') {
    for (const item of deep('search-result-item')) {
      const id = deep('[data-result]', item)[0]?.getAttribute('data-result');
      const title = clean(deep('h3', item)[0]?.textContent);
      if (id) add(title || id, 'https://patents.google.com/' + id, deep('a.pdfLink', item)[0]?.href, clean(deep('h4', item)[0]?.textContent));
    }
  } else if (site.kind === 'x') {
    for (const tweet of document.querySelectorAll('article[data-testid="tweet"]')) {
      const a = tweet.querySelector('a[href*="/status/"] time')?.closest('a');
      const text = clean(tweet.querySelector('[data-testid="tweetText"]')?.textContent);
      if (a) add(clean(tweet.querySelector('[data-testid="User-Name"]')?.textContent) + ': ' + text.slice(0, 100), a.href, '', text);
    }
  } else {
    // Result links recognised by their URL shape, which survives layout changes better than CSS classes.
    const best = new Map();
    for (const a of deep('a[href]')) {
      const url = safeURL(a.href);
      if (!url || !site.link.test(url)) continue;
      const text = clean(a.getAttribute('title') || a.textContent);
      const rank = a.getAttribute('title') || a.closest('h2, h3') ? 1 : 0;
      const old = best.get(url);
      if (text.length > 11 && (!old || rank > old.rank || (rank === old.rank && text.length > old.text.length))) best.set(url, { text, a, rank });
    }
    for (const [url, { text, a }] of best) add(text, url, '', clean(a.closest(site.card)?.textContent).slice(0, 500));
  }

  const rows = [...by.values()];
  if (auto) return { blocked: !rows.length && captchaFrame(), title: document.title, rows };
  try { localStorage.setItem(key, JSON.stringify(rows)); } catch (e) { alert('Lista nu a putut fi salvată: ' + e.message); return; }
  document.getElementById(panelId)?.remove();
  const host = document.createElement('div'); host.id = panelId; host.style.cssText = 'position:fixed;right:16px;bottom:16px;z-index:2147483647';
  const root = host.attachShadow({ mode: 'closed' });
  const style = document.createElement('style'); style.textContent = ':host{font:14px system-ui} section{width:300px;background:#202124;color:#fff;padding:14px;border:1px solid #777;border-radius:12px;box-shadow:0 6px 24px #0005} h2{font-size:16px;margin:0 0 8px} p{margin:8px 0;line-height:1.4} button{font:13px system-ui;background:#35363a;color:white;border:1px solid #888;border-radius:6px;padding:8px;margin:4px;cursor:pointer}'; root.append(style);
  const section = document.createElement('section'); root.append(section);
  const title = document.createElement('h2'); title.textContent = site.platform + ' · ' + rows.length + ' URL-uri salvate'; section.append(title);
  const msg = document.createElement('p'); msg.textContent = found ? `${found} rezultate pe pagina curentă; +${added} URL-uri noi.` : 'Nu am detectat rezultate cu link. Verifică dacă pagina este încărcată complet, apoi apasă din nou bookmarkul.'; section.append(msg);
  const note = document.createElement('p'); note.textContent = 'Treci la pagina următoare (sau derulează) și apasă din nou. La final: Export CSV.'; section.append(note);
  const button = (label, fn) => { const b = document.createElement('button'); b.textContent = label; b.onclick = fn; section.append(b); };
  const download = (ext, data, mime) => {
    if (!rows.length) { msg.textContent = 'Lista este goală.'; return; }
    const u = URL.createObjectURL(new Blob([data], { type: mime })); const a = document.createElement('a'); a.href = u;
    a.download = `${site.slug}-results-${new Date().toISOString().replace(/[:.]/g, '-')}.${ext}`;
    document.body.appendChild(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(u), 30000);
  };
  const csv = v => { let s = String(v ?? ''); if (/^[\s]*[=+\-@]/.test(s)) s = "'" + s; return '"' + s.replace(/"/g, '""') + '"'; };
  button('Export CSV', () => { const fields = ['title', 'url', 'pdf_url', 'info', 'first_seen', 'origins']; download('csv', '﻿' + [fields.join(','), ...rows.map(r => fields.map(f => csv(f === 'origins' ? JSON.stringify(r.origins) : r[f])).join(','))].join('\r\n'), 'text/csv;charset=utf-8'); });
  button('Export TXT', () => download('txt', [...new Set(rows.flatMap(r => [r.url, r.pdf_url].filter(Boolean)))].join('\n') + '\n', 'text/plain;charset=utf-8'));
  button('Șterge lista', () => { if (confirm('Ștergi rezultatele salvate pe acest domeniu?')) { localStorage.removeItem(key); host.remove(); } });
  button('Închide', () => host.remove());
  document.body.append(host);
})();
