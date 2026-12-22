#!/usr/bin/env node
/*
 * 公開した記事を X（旧Twitter）へ自動投稿する。
 *
 * 使い方:
 *   SLUGS="invoice-how-to receipt-how-to" node scripts/post-x.mjs      記事を投稿
 *   X_TEXT="任意の本文" X_URL="https://..." node scripts/post-x.mjs     任意の内容を投稿
 *   DRY_RUN=1 ...                                                      投稿せず本文だけ表示
 *
 * 必要なシークレット（4つとも無ければ、何もせず正常終了する）:
 *   X_API_KEY / X_API_SECRET / X_ACCESS_TOKEN / X_ACCESS_SECRET
 *   X Developer Portal で «Read and write» 権限のアプリを作り、
 *   Consumer Keys と Access Token and Secret を発行して登録する。
 */
import fs from 'node:fs';
import crypto from 'node:crypto';

const SITE = 'https://free-bizdocs.com';
const ENDPOINT = 'https://api.x.com/2/tweets';
const LIMIT = 280;
const URL_WEIGHT = 23;          // t.co 短縮後の固定長
const DRY = !!process.env.DRY_RUN;

const KEY = process.env.X_API_KEY || '';
const SECRET = process.env.X_API_SECRET || '';
const TOKEN = process.env.X_ACCESS_TOKEN || '';
const TSECRET = process.env.X_ACCESS_SECRET || '';

/* ---------------- OAuth 1.0a ---------------- */
const enc = (s) =>
  encodeURIComponent(String(s)).replace(/[!*'()]/g, (c) =>
    '%' + c.charCodeAt(0).toString(16).toUpperCase());

function authHeader(method, url) {
  const p = {
    oauth_consumer_key: KEY,
    oauth_nonce: crypto.randomBytes(16).toString('hex'),
    oauth_signature_method: 'HMAC-SHA1',
    oauth_timestamp: Math.floor(Date.now() / 1000).toString(),
    oauth_token: TOKEN,
    oauth_version: '1.0',
  };
  /* JSON ボディは署名に含めない（フォーム形式ではないため） */
  const base = [
    method.toUpperCase(),
    enc(url),
    enc(Object.keys(p).sort().map((k) => `${enc(k)}=${enc(p[k])}`).join('&')),
  ].join('&');
  const signingKey = `${enc(SECRET)}&${enc(TSECRET)}`;
  p.oauth_signature = crypto.createHmac('sha1', signingKey).update(base).digest('base64');
  return 'OAuth ' + Object.keys(p).sort()
    .map((k) => `${enc(k)}="${enc(p[k])}"`).join(', ');
}

/* ---------------- 本文の組み立て ---------------- */
/* URLは短縮後23文字として数える */
function weigh(text) {
  const withoutUrls = text.replace(/https?:\/\/\S+/g, '');
  const urls = text.match(/https?:\/\/\S+/g) || [];
  return [...withoutUrls].length + urls.length * URL_WEIGHT;
}

const TAGS = {
  '請求書': ['#請求書', '#フリーランス'],
  '見積書': ['#見積書', '#個人事業主'],
  '納品書': ['#納品書'],
  '発注書': ['#発注書'],
  '領収書': ['#領収書', '#経理'],
  '送付状': ['#送付状'],
  '電子印鑑': ['#電子印鑑', '#脱ハンコ'],
  '履歴書': ['#履歴書', '#転職'],
  '職務経歴書': ['#職務経歴書', '#転職'],
  'スキルシート': ['#スキルシート', '#エンジニア'],
  '退職': ['#退職', '#退職届'],
  '転職・就活': ['#就活', '#転職'],
  'エントリーシート': ['#エントリーシート', '#就活'],
  '税・経理': ['#経理', '#確定申告'],
  'PDF・ファイル': ['#PDF', '#業務効率化'],
};

function cardOf(slug) {
  const path = `blog/${slug}.html`;
  if (!fs.existsSync(path)) return null;
  const html = fs.readFileSync(path, 'utf8');
  const m = html.match(/<!--CARD([\s\S]*?)-->/);
  const g = (k) => {
    if (!m) return '';
    const mm = m[1].match(new RegExp(k + '\\s*=\\s*([^|]*?)\\s*(?:\\||$)', 'm'));
    return mm ? mm[1].trim() : '';
  };
  let title = g('h2');
  if (!title) {
    const t = html.match(/<title>(.*?)<\/title>/s);
    title = t ? t[1].replace(/｜Free BizDoc.*$/, '').trim() : slug;
  }
  return { slug, title, desc: g('desc'), tag: g('tag') };
}

function compose(card) {
  const url = `${SITE}/blog/${card.slug}`;
  const tags = (TAGS[card.tag] || ['#ビジネス書類']).join(' ');
  let desc = card.desc || '';
  /* 末尾の句点や「…」を整える */
  desc = desc.replace(/[…。]\s*$/, '');

  const assemble = (d) => [card.title, '', d ? d + '。' : '', d ? '' : null, url, tags]
    .filter((x) => x !== null).join('\n').replace(/\n{3,}/g, '\n\n');

  let text = assemble(desc);
  /* 長すぎる場合は説明文を削っていく */
  while (weigh(text) > LIMIT && desc.length > 0) {
    desc = desc.slice(0, Math.max(0, desc.length - 10)).replace(/[、。]$/, '');
    text = assemble(desc ? desc + '…' : '');
  }
  if (weigh(text) > LIMIT) text = `${card.title}\n\n${url}\n${tags}`;
  return text;
}

/* ---------------- 投稿 ---------------- */
async function post(text) {
  if (DRY) { console.log('--- DRY RUN ---\n' + text + `\n--- ${weigh(text)}/${LIMIT} 文字 ---`); return true; }
  const res = await fetch(ENDPOINT, {
    method: 'POST',
    headers: {
      Authorization: authHeader('POST', ENDPOINT),
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ text }),
  });
  const body = await res.text();
  if (res.ok) {
    let id = '';
    try { id = JSON.parse(body).data.id; } catch (e) { }
    console.log(`posted ok${id ? ' id=' + id : ''}`);
    return true;
  }
  console.log(`post failed: HTTP ${res.status} ${body.slice(0, 400)}`);
  return false;
}

/* ---------------- 本体 ---------------- */
const have = KEY && SECRET && TOKEN && TSECRET;
if (!have && !DRY) {
  console.log('X の認証情報が未設定のため投稿をスキップしました。'
    + ' GitHub Secrets に X_API_KEY / X_API_SECRET / X_ACCESS_TOKEN / X_ACCESS_SECRET を登録してください。');
  process.exit(0);
}

const texts = [];
if (process.env.X_TEXT) {
  texts.push([process.env.X_TEXT, process.env.X_URL].filter(Boolean).join('\n\n'));
} else {
  const slugs = (process.env.SLUGS || '').trim().split(/\s+/).filter(Boolean);
  for (const s of slugs) {
    const card = cardOf(s);
    if (!card) { console.log(`skip ${s}: blog/${s}.html が見つかりません`); continue; }
    texts.push(compose(card));
  }
}

if (!texts.length) { console.log('投稿する内容がありません。'); process.exit(0); }

let okCount = 0;
for (const [i, t] of texts.entries()) {
  if (i > 0) await new Promise((r) => setTimeout(r, 5000));  // 連投を少し空ける
  if (await post(t)) okCount++;
}
console.log(`${okCount}/${texts.length} 件を投稿しました。`);
/* 投稿失敗で記事公開のワークフロー全体を落とさない */
process.exit(0);
