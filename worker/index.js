// Serves the static site and counts finished conversions.
// The count is anonymous: no cookies, no IP address, no file names. Only
// "day, from format, to format, page language" and a running total.
//
// Table (created once in the D1 console):
//   CREATE TABLE counts (day TEXT, src TEXT, dst TEXT, lang TEXT, n INTEGER,
//                        PRIMARY KEY (day, src, dst, lang));

const WORD = /^[a-z0-9]{1,6}$/;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/c') {
      if (request.method !== 'POST') return new Response(null, { status: 405 });
      // Only our own pages may count (blocks other sites and most scripts).
      if (request.headers.get('Origin') !== url.origin) return new Response(null, { status: 403 });
      // At most 30 counts a minute from one visitor. The address is used only
      // for this check, in memory, and is never stored.
      if (env.COUNT_LIMIT) {
        const { success } = await env.COUNT_LIMIT.limit({ key: request.headers.get('CF-Connecting-IP') || 'unknown' });
        if (!success) return new Response(null, { status: 429 });
      }
      let body;
      try { body = await request.json(); } catch { return new Response(null, { status: 400 }); }
      const src = String(body.s || '').toLowerCase();
      const dst = String(body.d || '').toLowerCase();
      const lang = String(body.l || 'en').toLowerCase();
      if (!WORD.test(src) || !WORD.test(dst) || !/^[a-z]{2}$/.test(lang)) return new Response(null, { status: 400 });
      const day = new Date().toISOString().slice(0, 10);
      try {
        await env.DB.prepare(
          'INSERT INTO counts (day, src, dst, lang, n) VALUES (?1, ?2, ?3, ?4, 1) ' +
          'ON CONFLICT (day, src, dst, lang) DO UPDATE SET n = n + 1'
        ).bind(day, src, dst, lang).run();
      } catch (e) {
        console.log('count failed', e.message);
      }
      return new Response(null, { status: 204 });
    }
    return env.ASSETS.fetch(request);
  },
};
