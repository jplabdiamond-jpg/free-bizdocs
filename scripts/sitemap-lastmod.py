#!/usr/bin/env python3
"""デプロイ直前に sitemap.xml の <lastmod> を、各ページの元ファイルの最終コミット日に合わせる。

- 対象: <loc>https://free-bizdocs.com/...</loc> のうち、リポジトリ内に対応する .html があるもの。
  /path → path.html または path/index.html、/ → index.html。
- 日付は git log -1 --format=%cs（コミット日、YYYY-MM-DD）。対応ファイルが無い・履歴が無いURLは変更しない。
- 使い方: python3 scripts/sitemap-lastmod.py <リポジトリのディレクトリ> <書き換える sitemap.xml>
  リポジトリの sitemap.xml 自体は変えず、デプロイ用コピーだけを書き換える想定。
"""
import re, subprocess, sys, os

repo, target = sys.argv[1], sys.argv[2]
SITE = 'https://free-bizdocs.com'

def src_for(loc):
    path = loc[len(SITE):].split('#')[0].split('?')[0]
    path = path.strip('/')
    cands = ['index.html'] if not path else [path + '.html', path + '/index.html']
    for c in cands:
        if os.path.isfile(os.path.join(repo, c)):
            return c
    return None

cache = {}
def lastdate(rel):
    if rel not in cache:
        r = subprocess.run(['git', '-C', repo, 'log', '-1', '--format=%cs', '--', rel],
                           capture_output=True, text=True)
        cache[rel] = r.stdout.strip() or None
    return cache[rel]

xml = open(target, encoding='utf-8').read()
changed = 0

def fix(m):
    global changed
    block = m.group(0)
    loc = re.search(r'<loc>([^<]+)</loc>', block)
    if not loc or not loc.group(1).startswith(SITE):
        return block
    rel = src_for(loc.group(1))
    d = lastdate(rel) if rel else None
    if not d:
        return block
    if '<lastmod>' in block:
        new = re.sub(r'<lastmod>[^<]*</lastmod>', '<lastmod>' + d + '</lastmod>', block)
    else:
        new = block.replace('</loc>', '</loc><lastmod>' + d + '</lastmod>', 1)
    if new != block:
        changed += 1
    return new

xml = re.sub(r'<url>.*?</url>', fix, xml, flags=re.S)
open(target, 'w', encoding='utf-8').write(xml)
print(f'sitemap lastmod: {changed} URL(s) updated')
