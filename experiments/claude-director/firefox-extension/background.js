// Asks the director's local bridge for a search, opens it in a background tab, reads each result
// page with collect.js and sends the rows back. It only opens the search URLs built below, waits a
// fixed time between pages, and stops at any CAPTCHA or block. Nothing runs without a director.
'use strict';

const BRIDGE = 'http://127.0.0.1:8766';
const e = encodeURIComponent;

// page(q, i) = URL of result page i (from 0). null page = the site scrolls instead.
const SITES = {
  scholar: (q, i) => `https://scholar.google.com/scholar?q=${e(q)}&start=${i * 10}`,
  google: (q, i) => `https://www.google.com/search?q=${e(q)}&start=${i * 10}`,
  books: (q, i) => `https://www.google.com/search?q=${e(q)}&udm=36&start=${i * 10}`,
  github: (q, i) => `https://github.com/search?q=${e(q)}&type=repositories&p=${i + 1}`,
  patents: (q, i) => `https://patents.google.com/?q=${e(q)}&page=${i}`,
  ieee: (q, i) => `https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=${e(q)}&pageNumber=${i + 1}`,
  acm: (q, i) => `https://dl.acm.org/action/doSearch?AllField=${e(q)}&startPage=${i}`,
  ssrn: (q, i) => `https://papers.ssrn.com/sol3/results.cfm?txtKey_Words=${e(q)}&npage=${i + 1}`,
  researchgate: (q, i) => `https://www.researchgate.net/search/publication?q=${e(q)}&page=${i + 1}`,
  youtube: (q) => `https://www.youtube.com/results?search_query=${e(q)}`,
  x: (q) => `https://x.com/search?q=${e(q)}`
};
const SCROLLS = new Set(['youtube', 'x']);

const sleep = ms => new Promise(r => setTimeout(r, ms));

async function post(path, body) {
  const r = await fetch(BRIDGE + path, { method: 'POST', body: JSON.stringify(body) });
  return r.status === 200 ? r.json() : null;
}

function loaded(tabId) {
  return new Promise(resolve => {
    const done = () => { clearTimeout(timer); browser.tabs.onUpdated.removeListener(listener); resolve(); };
    const listener = (id, info, tab) => { if (id === tabId && info.status === 'complete' && tab.url !== 'about:blank') done(); };
    const timer = setTimeout(done, 45000);
    browser.tabs.onUpdated.addListener(listener);
  });
}

async function extract(tabId) {
  await browser.tabs.executeScript(tabId, { code: 'window.__rengineAuto = true;' });
  const [result] = await browser.tabs.executeScript(tabId, { file: 'collect.js' });
  return result;
}

// Some sites fill the list after the page has loaded, so an empty first read is retried.
async function read(tabId, settleMs) {
  let result;
  for (let attempt = 0; attempt < 5; attempt++) {
    await sleep(settleMs);
    result = await extract(tabId);
    if (result.blocked || result.filtered || result.rows.length) break;
  }
  return result;
}

async function runJob(job, settleMs = 2500) {
  const build = SITES[job.site];
  const report = body => post('/result', { id: job.id, ...body });
  if (!build) return report({ page: 0, rows: [], error: 'unknown site', done: true });
  const tab = await browser.tabs.create({ url: 'about:blank', active: false });
  let keepTab = false;
  const seen = new Set();
  try {
    for (let page = 0; page < job.pages; page++) {
      if (page > 0) await sleep(job.delay_s * 1000);
      if (page > 0 && SCROLLS.has(job.site)) {
        await browser.tabs.executeScript(tab.id, { code: 'window.scrollTo(0, document.documentElement.scrollHeight);' });
      } else {
        const ready = loaded(tab.id);
        await browser.tabs.update(tab.id, { url: build(job.query, page) });
        await ready;
      }
      const result = await read(tab.id, settleMs);
      const rows = result.rows.filter(r => !seen.has(r.url));
      rows.forEach(r => seen.add(r.url));
      const done = result.blocked || !rows.length || page === job.pages - 1;   // filtered = no rows
      // An empty page says what it was, so a consent wall or a new layout is visible in the log.
      const note = result.rows.length ? '' : `${result.unsupported ? 'unsupported page: ' : ''}${result.title || ''}`;
      const answer = await report({ page, rows, blocked: !!result.blocked, filtered: !!result.filtered, note, done });
      if (result.blocked) {
        keepTab = true;                       // leave the CAPTCHA for the person to see
        await browser.tabs.update(tab.id, { active: true });
      }
      if (done || !answer || answer.stop) break;   // the director no longer knows this job
    }
  } catch (error) {
    await report({ page: -1, rows: [], error: String(error?.message || error).slice(0, 300), done: true });
  } finally {
    if (!keepTab) await browser.tabs.remove(tab.id).catch(() => {});
  }
}

let busy = false;
async function poll() {
  if (busy) return;
  busy = true;
  try {
    const job = await post('/job', {});
    if (job) await runJob(job);
  } catch (error) { /* no director is listening */ }
  busy = false;
}

setInterval(poll, 3000);
