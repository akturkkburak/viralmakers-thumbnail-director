// Run inside a browser tab that is already on https://www.youtube.com (same-origin fetch),
// e.g. with the Playwright MCP browser_evaluate tool. Pass the handle list in H.
// Returns { handle: { videos: [{id,title,views,pub,dur}] } | { err } } from public channel pages.
async () => {
  const H = ['MrBeast', 'Sidemen', 'BetaSquad']; // <- edit per task
  const out = {};
  const walk = (o, k, acc) => {
    if (Array.isArray(o)) o.forEach(v => walk(v, k, acc));
    else if (o && typeof o === 'object') for (const [kk, v] of Object.entries(o)) { if (kk === k) acc.push(v); walk(v, k, acc); }
    return acc;
  };
  const tx = o => !o ? '' : (o.simpleText || (o.runs || []).map(r => r.text).join(''));
  for (const h of H) {
    try {
      const r = await fetch('/@' + h + '/videos?hl=en&gl=US');
      if (!r.ok) { out[h] = { err: r.status }; continue; }
      const m = (await r.text()).match(/var ytInitialData = (\{.*?\});<\/script>/s);
      if (!m) { out[h] = { err: 'nodata' }; continue; }
      const d = JSON.parse(m[1]);
      let vs = walk(d, 'videoRenderer', []).map(v => ({ id: v.videoId, title: tx(v.title), views: tx(v.viewCountText), pub: tx(v.publishedTimeText), dur: tx(v.lengthText) }));
      // Since 2026-12 channel pages use lockupViewModel (views/age live in metadataParts); search results still use videoRenderer.
      if (!vs.length) vs = walk(d, 'lockupViewModel', []).map(v => {
        const md = v.metadata?.lockupMetadataViewModel;
        const parts = walk(md?.metadata || {}, 'metadataParts', []).flat();
        const vp = parts.find(p => /view/i.test(p.accessibilityLabel || ''));
        const pp = parts.find(p => /ago/i.test(p.accessibilityLabel || p.text?.content || ''));
        return { id: v.contentId, title: md?.title?.content, views: vp?.text?.content || '', pub: pp?.text?.content || '', dur: '' };
      });
      out[h] = { videos: vs };
    } catch (e) { out[h] = { err: String(e) }; }
    await new Promise(r => setTimeout(r, 800));
  }
  return out;
}
// Own channel, full list: open /@akturkkburak/videos?hl=tr, scroll to the bottom in a loop, then read
// each ytd-rich-item-renderer's innerText (duration | title | views | age) and the watch?v= id.
