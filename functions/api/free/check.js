// 無料ツールのレート制限（ネットワーク単位・直近1時間に2枚まで）。認証不要。
// 都度払い（1日パス）の署名 Cookie(fb_pass) が有効な間は無制限に解放する。
import { json, verifyPassToken, getCookie } from '../../_lib.js';

const WINDOW = 3600;  // 秒
const LIMIT = 2;

// 日次の利用集計（収益化の判断用）。free_usage は1時間で消えるため、
// 「何枚発行されたか」「何回 上限に当たったか」をページ別・日別に残す。個人情報は持たない。
const DAILY_DDL = 'CREATE TABLE IF NOT EXISTS free_daily (day TEXT NOT NULL, page TEXT NOT NULL, issued INTEGER NOT NULL DEFAULT 0, blocked INTEGER NOT NULL DEFAULT 0, passed INTEGER NOT NULL DEFAULT 0, PRIMARY KEY (day, page))';
function pageOf(request) {
  try { const r = request.headers.get('Referer'); if (r) return (new URL(r).pathname || '/').slice(0, 80); } catch (e) {}
  return '(unknown)';
}
async function bumpDaily(env, request, col) {
  try {
    const day = new Date(Date.now() + 9 * 3600 * 1000).toISOString().slice(0, 10); // JST
    await env.DB.batch([
      env.DB.prepare(DAILY_DDL),
      env.DB.prepare(`INSERT INTO free_daily (day, page, ${col}) VALUES (?, ?, 1) ON CONFLICT(day, page) DO UPDATE SET ${col} = ${col} + 1`).bind(day, pageOf(request)),
    ]);
  } catch (e) { /* 計測失敗は無視 */ }
}

// レート制限のキー。IPv6は /64 プレフィックスで束ねる。
// （家庭用IPv6はプライバシー拡張で末尾64bitが頻繁に変わり、/128のままだと
//   制限をすり抜けてしまうため。IPv4はそのまま使う。）
export function ipKey(request) {
  const raw = (request.headers.get('CF-Connecting-IP')
    || request.headers.get('X-Forwarded-For') || 'unknown').split(',')[0].trim();
  if (raw.indexOf(':') >= 0 && raw !== 'unknown') {
    // IPv6: 先頭4グループ（/64）だけを残す
    const head = raw.split('::')[0].split(':').filter(Boolean).slice(0, 4);
    if (head.length) return 'v6/' + head.join(':') + '::/64';
  }
  return 'v4/' + raw;
}

// 残回数の確認（消費しない）
export async function onRequestGet(context) {
  const { env, request } = context;
  // 1日パスが有効なら無制限
  const pass = await verifyPassToken(env.SESSION_SECRET, getCookie(request, 'fb_pass'));
  if (pass) return json({ remaining: 999, limit: LIMIT, pass: true, pass_until: Math.floor(pass / 1000) });
  const ip = ipKey(request);
  const since = Math.floor(Date.now() / 1000) - WINDOW;
  const row = await env.DB.prepare('SELECT COUNT(*) AS n FROM free_usage WHERE ip = ? AND ts > ?').bind(ip, since).first();
  const used = (row && row.n) || 0;
  return json({ remaining: Math.max(0, LIMIT - used), limit: LIMIT });
}

// 1枚消費（発行の直前に呼ぶ）
export async function onRequestPost(context) {
  const { env, request } = context;
  // 1日パスが有効なら消費せず無制限に許可
  const pass = await verifyPassToken(env.SESSION_SECRET, getCookie(request, 'fb_pass'));
  if (pass) { context.waitUntil(bumpDaily(env, request, 'passed')); return json({ ok: true, remaining: 999, limit: LIMIT, pass: true }); }
  const ip = ipKey(request);
  const now = Math.floor(Date.now() / 1000);
  const since = now - WINDOW;
  const row = await env.DB.prepare('SELECT COUNT(*) AS n, MIN(ts) AS oldest FROM free_usage WHERE ip = ? AND ts > ?').bind(ip, since).first();
  const used = (row && row.n) || 0;
  if (used >= LIMIT) {
    const oldest = (row && row.oldest) || now;
    const retryMin = Math.max(1, Math.ceil((oldest + WINDOW - now) / 60));
    context.waitUntil(bumpDaily(env, request, 'blocked'));
    return json({ ok: false, remaining: 0, retry_min: retryMin, limit: LIMIT }, 429);
  }
  await env.DB.prepare('INSERT INTO free_usage (ip, ts) VALUES (?, ?)').bind(ip, now).run();
  context.waitUntil(bumpDaily(env, request, 'issued'));
  // 古い行を掃除（ベストエフォート）
  try { await env.DB.prepare('DELETE FROM free_usage WHERE ts < ?').bind(since - WINDOW).run(); } catch (e) {}
  return json({ ok: true, remaining: Math.max(0, LIMIT - used - 1), limit: LIMIT });
}
