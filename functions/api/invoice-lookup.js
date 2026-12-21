// 国税庁「適格請求書発行事業者公表システム」Web-API への中継。
// ブラウザから直接は叩けない（アプリケーションIDの秘匿・CORS）ため Pages Function で中継する。
// 国税庁API仕様: 1リクエスト最大10件 / type=21(JSON) / 登録番号は "T"+13桁 / kind 1=個人 2=法人。
//
// GET  /api/invoice-lookup?n=1234567890123   … 単体照会（既存UIの契約を維持）
// POST /api/invoice-lookup  {numbers:[...]} または {text:"改行区切り"} … 一括照会
//
// env.NTA_APP_ID が未設定のときは 501 {pending:true} を返し、画面は
// 「形式チェックのみ＋国税庁サイト誘導」にフォールバックする。
import { json } from '../_lib.js';

const ENDPOINT = 'https://web-api.invoice-kohyo.nta.go.jp/1/num';
const PER_REQUEST = 10;   // 国税庁API側の上限
const MAX_NUMBERS = 100;  // 当サービス側の上限（濫用防止）

// 全角→半角、記号・空白を除去し "T"+13桁 に正規化する。
export function normalizeNumber(raw) {
  let s = String(raw || '')
    .replace(/[Ａ-Ｚａ-ｚ０-９]/g, (c) => String.fromCharCode(c.charCodeAt(0) - 0xFEE0))
    .toUpperCase()
    .replace(/[\s\-‐-―ー−_．.,、]/g, '');
  if (/^\d{13}$/.test(s)) s = 'T' + s;
  return s;
}
const isValidFormat = (s) => /^T\d{13}$/.test(s);

// 公表データ1件 → 画面用の行。取消・失効を明示する。
function toRow(a) {
  const disposalDate = a.disposalDate || '';
  const expireDate = a.expireDate || '';
  const kind = String(a.kind || '');
  return {
    number: 'T' + String(a.registratedNumber || '').replace(/^T/, ''),
    status: disposalDate ? '取消' : (expireDate ? '失効' : '有効'),
    name: a.name || '',
    kind: kind === '1' ? '個人' : (kind === '2' ? '法人' : ''),
    registrationDate: a.registrationDate || '',
    disposalDate,
    expireDate,
    tradeName: a.tradeName || '',
    address: a.address || a.addressInside || '',
  };
}

async function fetchChunk(appId, numbers) {
  const url = `${ENDPOINT}?id=${encodeURIComponent(appId)}&number=${encodeURIComponent(numbers.join(','))}&type=21&history=0`;
  let res;
  // User-Agent が無いと国税庁側は 403 を返す（公表サイト FAQ 4-8）。Workers の fetch は既定で付けないため明示する。
  try { res = await fetch(url, { headers: { Accept: 'application/json', 'User-Agent': 'FreeBizDoc-InvoiceCheck/1.0 (+https://free-bizdocs.com/tools/invoice-check)' } }); }
  catch (e) { return { error: 'nta_unreachable' }; }
  if (!res.ok) {
    // 国税庁側のエラー本文（errors[].code など）を短く返す。アプリケーションIDは含まれない。
    let detail = '';
    try { detail = (await res.text()).split(appId).join('***').replace(/\s+/g, ' ').slice(0, 300); } catch (e) {}
    return { error: 'nta_http_' + res.status, detail };
  }
  let data;
  try { data = await res.json(); } catch (e) { return { error: 'nta_bad_json' }; }
  const list = Array.isArray(data && data.announcement) ? data.announcement : [];
  return { rows: list.map(toRow), lastUpdateDate: (data && data.lastUpdateDate) || '' };
}

// --- 単体照会（既存UIの契約）---
export async function onRequestGet(context) {
  const { env, request } = context;
  const n = normalizeNumber(new URL(request.url).searchParams.get('n') || '');
  if (!isValidFormat(n)) return json({ error: 'bad_format' }, 400);
  if (!env || !env.NTA_APP_ID) return json({ pending: true }, 501);

  const r = await fetchChunk(env.NTA_APP_ID, [n]);
  if (r.error) return json({ error: r.error, detail: r.detail || '' });
  const row = r.rows[0];
  if (!row) return json({ registered: false });
  return json({
    registered: true,
    name: row.name,
    registeredDate: row.registrationDate,
    address: row.address,
    disposalDate: row.disposalDate,
    expireDate: row.expireDate,
    kind: row.kind,
    status: row.status,
  });
}

// --- 一括照会 ---
export async function onRequestPost(context) {
  const { env, request } = context;
  let body = {};
  try { body = await request.json(); } catch (e) {}
  const input = Array.isArray(body.numbers) ? body.numbers : String(body.text || '').split(/[\r\n,、\s]+/);

  const seen = new Set();
  const valid = [];
  const invalid = [];
  for (const raw of input) {
    if (!String(raw || '').trim()) continue;
    if (seen.size >= MAX_NUMBERS) break;
    const n = normalizeNumber(raw);
    if (seen.has(n)) continue;
    seen.add(n);
    if (isValidFormat(n)) valid.push(n);
    else invalid.push({ number: String(raw).trim(), status: '形式エラー', name: '', kind: '', registrationDate: '', disposalDate: '', expireDate: '', tradeName: '', address: '' });
  }
  if (!valid.length && !invalid.length) return json({ error: 'empty' }, 400);
  if (!env || !env.NTA_APP_ID) return json({ pending: true, invalid, validCount: valid.length }, 501);

  let rows = [];
  let lastUpdateDate = '';
  for (let i = 0; i < valid.length; i += PER_REQUEST) {
    const r = await fetchChunk(env.NTA_APP_ID, valid.slice(i, i + PER_REQUEST));
    if (r.error) return json({ error: r.error, detail: r.detail || '' });
    rows = rows.concat(r.rows);
    if (r.lastUpdateDate) lastUpdateDate = r.lastUpdateDate;
  }

  const found = new Set(rows.map((r) => r.number));
  const missing = valid.filter((n) => !found.has(n)).map((n) => ({
    number: n, status: '該当なし', name: '', kind: '', registrationDate: '',
    disposalDate: '', expireDate: '', tradeName: '', address: '',
  }));

  return json({ ok: true, lastUpdateDate, rows: rows.concat(missing, invalid) });
}
