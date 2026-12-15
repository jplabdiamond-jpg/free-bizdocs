#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Make OG images for EN drafts that don't have one yet (en/blog/og/<slug>.jpg).
Unlike gen_en_og.py, a slug whose photo fetch fails is skipped (no flat fallback),
so a later run can retry. publish-en.mjs only publishes drafts that have an OG image.
  python3 scripts/content/ensure_en_og.py            # from repo root
"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
DRAFTS = os.path.join(ROOT, "en", "blog", "_drafts")
OG = os.path.join(ROOT, "en", "blog", "og")
os.makedirs(OG, exist_ok=True)
sys.argv = [sys.argv[0], OG]   # gen_en_og reads its output dir at import
import gen_en_og as G
import thumb_core as T
import en_data
drafts = {f[:-5] for f in os.listdir(DRAFTS) if f.endswith(".html")} if os.path.isdir(DRAFTS) else set()
todo = [a for a in en_data.ARTICLES if a["slug"] in drafts and not os.path.exists(os.path.join(OG, a["slug"] + ".jpg"))]
print("missing OG:", len(todo))
made, skipped = [], []
fails = 0  # stop after 3 failures in a row (image service rate limit); later runs continue
orig_fallback = T.fallback_bg
class _NoPhoto(Exception): pass
def _no_fallback(*a, **k): raise _NoPhoto()
T.fallback_bg = _no_fallback
for a in todo:
    try:
        G.render(a)
        made.append(a["slug"]); fails = 0
    except _NoPhoto:
        skipped.append(a["slug"]); fails += 1
        if fails >= 3:
            break
    time.sleep(3)
T.fallback_bg = orig_fallback
print("made:", len(made), "skipped (retry later):", " ".join(skipped))
