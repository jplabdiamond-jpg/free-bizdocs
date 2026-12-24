#!/usr/bin/env python3
"""
内部リンクの自動生成（日本語ブログ）。何度実行しても同じ結果になる（冪等）。

- blog.html: カテゴリ別の記事一覧（カテゴリから探す）を生成。カード一覧（.blist）は触らない。
- blog/<slug>.html: 既存の「関連ツール・記事」の直後に「同じカテゴリの記事」を最大5件。
- 書類作成ページ・計算ツール: 「関連記事・用語解説」に該当カテゴリの全記事を追加。

記事の一覧・タイトルは blog.html のカード（公開済みのみ）から読む。_drafts は対象外。
生成部分はコメント <!--xxx--> ... <!--/xxx--> で囲み、毎回作り直す。
auto-publish（scripts/publish.mjs）から記事公開のたびに呼ばれる。

2026-12-24: Search Console で「検出 - インデックス未登録」が日本語記事60本。
新しい記事ほど他ページからのリンクが少なかったため追加。
"""
import html
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

CATS = [
    ('invoice', '請求書'),
    ('quote', '見積書'),
    ('receipt', '領収書'),
    ('delivery', '納品書・受領書'),
    ('po', '発注書'),
    ('rirekisho', '履歴書'),
    ('shokumu', '職務経歴書'),
    ('apply', 'ES・送付状'),
    ('taishoku', '退職'),
    ('inkan', '印鑑・電子印鑑'),
    ('tax', '税金・開業'),
    ('other', 'その他・便利な使い方'),
]
CAT_NAME = dict(CATS)
# 記事が少ないカテゴリで「同じカテゴリの記事」を埋めるときの補助カテゴリ
FALLBACK = {'apply': 'rirekisho', 'delivery': 'invoice', 'po': 'quote', 'inkan': 'invoice',
            'tax': 'invoice', 'other': 'invoice', 'shokumu': 'rirekisho', 'taishoku': 'shokumu'}


def cat_of(slug):
    if slug == 'tekikaku-number' or slug.startswith('invoice-'):
        return 'invoice'
    if slug.startswith('quote-'):
        return 'quote'
    if slug.startswith('receipt-'):
        return 'receipt'
    if slug.startswith(('delivery-', 'juryosho-')) or slug in ('buppin-juryosho', 'kenshusho-juryosho'):
        return 'delivery'
    if slug.startswith('purchase-order-') or slug == 'order-acknowledgment':
        return 'po'
    if slug.startswith('rirekisho-'):
        return 'rirekisho'
    if slug.startswith('shokumu-'):
        return 'shokumu'
    if slug.startswith(('entrysheet-', 'es-', 'soufu-', 'shiboudouki-', 'skillsheet-')):
        return 'apply'
    if slug.startswith('taishoku-'):
        return 'taishoku'
    if slug.startswith('inkan-'):
        return 'inkan'
    if slug.startswith(('genzei-', 'shouhizei-', 'aoiro-', 'kaigyo-', 'keihi-', 'kazei-', 'dencho-')):
        return 'tax'
    return 'other'


def read(p):
    with open(p, encoding='utf-8') as f:
        return f.read()


def write_if_changed(p, s, old):
    if s != old:
        with open(p, 'w', encoding='utf-8') as f:
            f.write(s)
        return True
    return False


def put_block(s, name, block, anchor_re, before=True):
    """<!--name-->...<!--/name--> を置き換え。無ければ anchor_re の前（後）に挿入。"""
    full = f'<!--{name}-->{block}<!--/{name}-->'
    pat = re.compile(r'<!--' + re.escape(name) + r'-->.*?<!--/' + re.escape(name) + r'-->', re.S)
    if pat.search(s):
        return pat.sub(lambda m: full, s, count=1)
    m = re.search(anchor_re, s)
    if not m:
        return None
    i = m.start() if before else m.end()
    return s[:i] + full + '\n' + s[i:]


def strip_blocks(s, *names):
    for n in names:
        s = re.sub(r'<!--' + re.escape(n) + r'-->.*?<!--/' + re.escape(n) + r'-->\n?', '', s, flags=re.S)
    return s


def linked_slugs(s):
    return set(re.findall(r'href="(?:https://free-bizdocs\.com)?/blog/([a-z0-9-]+)"', s))


# ---- 公開済み記事（blog.html のカード、新しい順） ----
idx_path = 'blog.html'
idx = read(idx_path)
m = re.search(r'<div class="blist">(.*?)</div>', idx, re.S)
if not m:
    sys.exit('blog.html: .blist not found')
cards = re.findall(r'<a class="bcard" href="/blog/([a-z0-9-]+)">.*?<h2>(.*?)</h2>', m.group(1), re.S)
arts = []
seen = set()
for slug, h2 in cards:
    if slug in seen or not os.path.isfile(f'blog/{slug}.html'):
        continue
    seen.add(slug)
    arts.append((slug, html.unescape(re.sub(r'<[^>]+>', '', h2)).strip()))
title = dict(arts)
bycat = {k: [] for k, _ in CATS}
for slug, _ in arts:
    bycat[cat_of(slug)].append(slug)

esc = lambda t: html.escape(t, quote=True)

# ---- 1) blog.html：カテゴリ別一覧 ----
chips = ''.join(
    f'<a href="#c-{k}">{esc(n)}<small>{len(bycat[k])}</small></a>' for k, n in CATS if bycat[k])
nav = f'\n<nav class="bcats" aria-label="カテゴリから探す">{chips}</nav>\n'
secs = []
for k, n in CATS:
    if not bycat[k]:
        continue
    lis = ''.join(f'<li><a href="/blog/{s}">{esc(title[s])}</a></li>' for s in bycat[k])
    secs.append(f'<section class="bcat" id="c-{k}"><h2>{esc(n)}の記事<small>{len(bycat[k])}本</small></h2><ul>{lis}</ul></section>')
lists = ('\n<div class="bcatwrap"><h2 class="bcath">カテゴリ別の記事一覧</h2>\n' + '\n'.join(secs) + '\n</div>\n')
new = put_block(idx, 'catnav', nav, r'<div class="blist">')
new = put_block(new, 'catlist', lists, r'<footer class="ft">')
css = ('.bcats{max-width:860px;margin:0 auto;padding:0 20px 18px;display:flex;flex-wrap:wrap;gap:8px}'
       '.bcats a{font-size:13px;font-weight:700;color:var(--ac);background:var(--ac-s);border-radius:999px;padding:6px 12px;text-decoration:none}'
       '.bcats a small{font-weight:600;color:var(--mut);margin-left:5px;font-size:11.5px}'
       '.bcatwrap{max-width:860px;margin:0 auto;padding:0 20px 50px}'
       '.bcath{font-size:clamp(19px,3vw,23px);font-weight:900;margin:0 0 4px;padding-top:14px;border-top:2px solid var(--ac-s)}'
       '.bcat{scroll-margin-top:70px;margin:18px 0 0}.bcat h2{font-size:16px;font-weight:800;margin:0 0 8px}'
       '.bcat h2 small{font-size:12px;font-weight:600;color:var(--faint);margin-left:8px}'
       '.bcat ul{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:4px 18px}'
       '@media(max-width:680px){.bcat ul{grid-template-columns:1fr}}'
       '.bcat li{font-size:14px;line-height:1.6;padding:4px 0;border-bottom:1px dashed var(--bd)}'
       '.bcat a{color:inherit;text-decoration:none}.bcat a:hover{color:var(--ac);text-decoration:underline}')
new = put_block(new, 'catcss', '<style>' + css + '</style>', r'</head>')
if new is None:
    sys.exit('blog.html: anchor not found')
changed = ['blog.html'] if write_if_changed(idx_path, new, idx) else []

# ---- 2) 各記事：同じカテゴリの記事 ----
REL_N = 5
for slug, _ in arts:
    p = f'blog/{slug}.html'
    s = read(p)
    base = strip_blocks(s, 'relauto')
    have = linked_slugs(base) | {slug}
    c = cat_of(slug)
    lst = bycat[c]
    i = lst.index(slug)
    cand = lst[i + 1:] + lst[:i]
    if len(cand) < REL_N and FALLBACK.get(c):
        cand += [x for x in bycat[FALLBACK[c]] if x not in cand]
    pick = [x for x in cand if x not in have][:REL_N]
    if not pick:
        continue
    links = ''.join(f'<a href="/blog/{x}">{esc(title[x])}</a>' for x in pick)
    block = f'<div class="rel"><b>{esc(CAT_NAME[c])}のほかの記事</b>{links}</div>'
    if '<!--relauto-->' in s:
        new = put_block(s, 'relauto', block, r'$')
    else:
        mm = re.search(r'<div class="rel">.*?</div>', s, re.S)
        if mm:
            new = s[:mm.end()] + '\n<!--relauto-->' + block + '<!--/relauto-->' + s[mm.end():]
        else:
            new = put_block(s, 'relauto', block, r'<p class="note">|</article>')
    if new and write_if_changed(p, new, s):
        changed.append(p)

# ---- 3) 書類作成ページ・計算ツールから記事へ ----
def sel(*keys, extra=(), only=None):
    out = []
    for k in keys:
        out += bycat[k]
    out += [x for x in extra if x in title]
    if only:
        out = [x for x in only if x in title]
    r = []
    for x in out:
        if x not in r:
            r.append(x)
    return r


PAGES = {
    'invoice.html': sel('invoice'),
    'quote.html': sel('quote'),
    'receipt.html': sel('receipt'),
    'delivery.html': sel('delivery'),
    'purchase-order.html': sel('po'),
    'rirekisho.html': sel('rirekisho'),
    'shokumu.html': sel('shokumu'),
    'taishoku.html': sel('taishoku'),
    'entrysheet.html': sel('apply', extra=['rirekisho-motivation', 'rirekisho-jikopr', 'rirekisho-chosho']),
    'shiboudouki.html': sel(only=['rirekisho-motivation', 'entrysheet-motivation', 'shokumu-motivation', 'rirekisho-jikopr', 'shokumu-jikopr']),
    'soufu.html': sel('apply', extra=['rirekisho-mailing', 'rirekisho-web']),
    'skillsheet.html': sel(only=['shokumu-skills', 'shokumu-how-to', 'shokumu-summary', 'shokumu-jikopr', 'shokumu-mikeiken', 'shokumu-pages']),
    'inkan.html': sel('inkan', extra=['invoice-kakuin-position', 'quote-stamp']),
    'kakutei-shinkoku.html': sel('tax'),
    'tools/gensen.html': sel(only=['genzei-towa', 'genzei-keisan', 'genzei-taishou', 'invoice-withholding']),
    'tools/shouhizei.html': sel(only=['shouhizei-hasu', 'invoice-tax-rounding', 'invoice-tax-in-out', 'invoice-multi-tax-rate', 'invoice-system-basics']),
    'tools/inshi.html': sel(only=['receipt-stamp-duty', 'receipt-stamp-bearer', 'receipt-warihan', 'order-acknowledgment', 'receipt-how-to']),
    'tools/furikomi.html': sel(only=['invoice-bank-info', 'invoice-payment-due', 'invoice-how-to']),
    'tools/hiwari.html': sel(only=['invoice-monthly-each', 'invoice-payment-due', 'invoice-tax-rounding']),
    'tools/invoice-check.html': sel(only=['tekikaku-number', 'invoice-qualified-items', 'invoice-system-basics', 'receipt-qualified']),
    'tools/templates.html': sel(only=['invoice-free-template', 'quote-free-template', 'receipt-free-template', 'purchase-order-template', 'rirekisho-free-template', 'shokumu-free-template', 'soufu-template']),
}
PILL = 'font-size:13.5px;font-weight:700;color:var(--ac);background:var(--ac-s);border-radius:999px;padding:7px 13px;text-decoration:none'
MAX_PILLS = 30

for p, slugs in PAGES.items():
    if not os.path.isfile(p) or not slugs:
        continue
    s = read(p)
    base = strip_blocks(s, 'bloglinks')
    if 'tools/' in p:  # 計算ツール（calc.css）
        have = linked_slugs(base)
        pick = [x for x in slugs if x not in have][:MAX_PILLS]
        if not pick:
            continue
        lis = ''.join(f'<li><a href="/blog/{x}" style="color:var(--ai);font-weight:700">{esc(title[x])}</a></li>' for x in pick)
        block = (f'<section class="container sec"><h2>あわせて読みたい</h2><div class="prose">'
                 f'<ul style="display:grid;gap:6px">{lis}</ul></div></section>')
        new = put_block(s, 'bloglinks', block, r'<section class="container bridge">|</main>')
    else:
        sec = re.search(r'関連記事・用語解説</h2>.*?<div style="display:flex;flex-wrap:wrap;gap:8px">(.*?)</div>', base, re.S)
        if sec:  # 既存の「関連記事・用語解説」の中、「すべて見る」の前に追加
            have = linked_slugs(sec.group(1))
            pick = [x for x in slugs if x not in have][:max(0, MAX_PILLS - len(have))]
            if not pick:
                continue
            block = ''.join(f'\n    <a href="/blog/{x}" style="{PILL}">{esc(title[x])}</a>' for x in pick) + '\n    '
            if '<!--bloglinks-->' in s:
                new = put_block(s, 'bloglinks', block, r'$')
            else:
                start = sec.start(1)
                allm = re.search(r'<a href="/blog"[^>]*>すべて見る', s[start:start + len(sec.group(1)) + 200])
                at = start + allm.start() if allm else start + len(sec.group(1))
                new = s[:at] + '<!--bloglinks-->' + block + '<!--/bloglinks-->' + s[at:]
        else:  # セクションごと追加
            pick = slugs[:MAX_PILLS]
            pills = ''.join(f'\n    <a href="/blog/{x}" style="{PILL}">{esc(title[x])}</a>' for x in pick)
            block = ('\n<section style="max-width:860px;margin:0 auto;padding:6px 20px 0">\n'
                     '  <h2 style="font-size:clamp(18px,3vw,22px);font-weight:900;margin:0 0 6px">関連記事・用語解説</h2>\n'
                     '  <p style="color:var(--mut);font-size:14px;margin:0 0 12px">書き方や用語の意味、よくある疑問をまとめています。</p>\n'
                     f'  <div style="display:flex;flex-wrap:wrap;gap:8px">{pills}\n'
                     '    <a href="/blog" style="font-size:13.5px;font-weight:700;color:var(--mut);border:1px solid var(--bd);border-radius:999px;padding:7px 13px;text-decoration:none">すべて見る →</a>\n'
                     '  </div>\n</section>\n')
            new = put_block(s, 'bloglinks', block, r'<div class="faqwrap">|<footer')
    if new and write_if_changed(p, new, s):
        changed.append(p)

print(f'build-internal-links: {len(arts)} articles, {len(changed)} files changed')
