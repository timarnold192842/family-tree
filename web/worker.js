// The passcode page in front of the family site. Every request comes here first (run_worker_first in wrangler.jsonc).
// Two secrets, set with "npx wrangler secret put": PASSCODE and SESSION_KEY. Without both, nothing is served.
// Changing either one signs everybody out.
const COOKIE = '__Host-family', DAYS = 60, enc = new TextEncoder();
const hex = b => [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');

async function sign(env, text) {
  const key = await crypto.subtle.importKey('raw', enc.encode(env.SESSION_KEY + '\n' + env.PASSCODE), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return hex(await crypto.subtle.sign('HMAC', key, enc.encode(text)));
}
function same(a, b) { // takes as long for a near miss as for a far one
  let d = a.length ^ b.length;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i % (b.length || 1));
  return d === 0;
}
async function signedIn(req, env) {
  const m = (req.headers.get('Cookie') || '').match(/(?:^|;\s*)__Host-family=(\d+)\.([0-9a-f]{64})(?:;|$)/);
  return !!m && Number(m[1]) > Date.now() && same(await sign(env, 'session ' + m[1]), m[2]);
}
const SAFE = { 'X-Robots-Tag': 'noindex, nofollow, noarchive, noimageindex', 'Referrer-Policy': 'no-referrer', 'X-Content-Type-Options': 'nosniff', 'X-Frame-Options': 'DENY' };

const page = (msg, status) => new Response(`<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Family site</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow">
<style>:root{color-scheme:light dark}body{margin:0;min-height:100dvh;display:grid;place-items:center;font:18px/1.5 Georgia,serif;background:light-dark(#f6f1e7,#1d1b18);color:light-dark(#2d2a26,#eee6d8)}
form{width:min(20rem,86vw)}h1{font-size:1.5rem;margin:0 0 .3rem}label{display:block;margin:1rem 0 .3rem}input,button{box-sizing:border-box;width:100%;font:inherit;padding:.65rem .8rem;border-radius:8px;border:1px solid #8a7f70}
button{margin-top:.8rem;background:#6b4a2b;color:#fff;border:0;cursor:pointer}p{margin:.2rem 0}.no{color:light-dark(#a02a1c,#ff9d8c)}</style></head>
<body><form method="post" action="/sign-in"><h1>Family site</h1><p>This site is for family.</p>
<label for="p">Passcode</label><input id="p" name="passcode" type="password" autocomplete="current-password" maxlength="200" required autofocus>
${msg ? `<p class="no" role="alert">${msg}</p>` : ''}<button>Open</button></form></body></html>`,
  { status, headers: { ...SAFE, 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store', 'Content-Security-Policy': "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'" } });

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (!env.PASSCODE || !env.SESSION_KEY) return new Response('Not set up yet.', { status: 503, headers: { ...SAFE, 'Cache-Control': 'no-store' } });
    if (url.pathname === '/robots.txt') return new Response('User-agent: *\nDisallow: /\n', { headers: SAFE });

    if (url.pathname === '/sign-in' && req.method === 'POST') {
      const who = req.headers.get('CF-Connecting-IP') || 'unknown';
      if (!(await env.TRIES.limit({ key: who })).success) return page('Too many tries. Wait a minute, then try again.', 429);
      if (Number(req.headers.get('Content-Length') || 0) > 2000) return page('That isn’t the passcode.', 401);
      let said = '';
      try { said = String((await req.formData()).get('passcode') || '').trim(); } catch { /* not a form */ }
      if (!same(await sign(env, 'try ' + said), await sign(env, 'try ' + env.PASSCODE.trim()))) return page('That isn’t the passcode.', 401);
      const until = Date.now() + DAYS * 864e5;
      return new Response(null, { status: 303, headers: { ...SAFE, Location: '/', 'Cache-Control': 'no-store',
        'Set-Cookie': `${COOKIE}=${until}.${await sign(env, 'session ' + until)}; Path=/; Max-Age=${DAYS * 86400}; Secure; HttpOnly; SameSite=Lax` } });
    }
    if (!(await signedIn(req, env))) return page('', 401);
    if (req.method !== 'GET' && req.method !== 'HEAD') return new Response('No.', { status: 405, headers: SAFE });

    const got = await env.ASSETS.fetch(req), res = new Response(got.body, got);
    for (const [k, v] of Object.entries(SAFE)) res.headers.set(k, v);
    res.headers.set('Cache-Control', 'private, no-cache'); // only in the reader's own browser, checked each time
    return res;
  }
};
