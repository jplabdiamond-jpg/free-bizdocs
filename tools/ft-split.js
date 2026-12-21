/* PDFの分割・ページ編集。抽出／削除／並べ替え／回転をサムネイル上で行う。ブラウザ内完結。 */
(function () {
  'use strict';
  var src = null;        // {name,size,buf,numPages}
  var pages = [];        // {orig:0始まりの元ページ番号, rot:0|90|180|270, sel:bool, cv:canvas}
  var busy = false;

  var grid = FT.$('pgrid'), barEl = FT.$('ftbar'), emptyEl = FT.$('empty'),
    optEl = FT.$('opts'), runEl = FT.$('run');

  function selCount() { return pages.filter(function (p) { return p.sel; }).length; }

  function sync() {
    var has = !!src;
    emptyEl.style.display = has ? 'none' : '';
    [barEl, grid, optEl].forEach(function (e) { e.style.display = has ? '' : 'none'; });
    if (!has) return;
    var n = selCount();
    FT.$('cnt').innerHTML = '<b>' + pages.length + '</b> ページ' + (n ? '（<b>' + n + '</b> ページ選択中）' : '');
    var mode = FT.$('mode').value;
    runEl.disabled = busy || pages.length === 0 ||
      (mode === 'extract' && n === 0) ||
      (mode === 'remove' && (n === 0 || n === pages.length));
    var lbl = FT.$('runlabel');
    if (mode === 'extract') lbl.textContent = n ? '選択した' + n + 'ページを取り出す' : 'ページを選択してください';
    else if (mode === 'remove') lbl.textContent = n ? '選択した' + n + 'ページを削除して保存' : '削除するページを選択してください';
    else if (mode === 'each') lbl.textContent = pages.length + '個のPDFに分割（ZIP）';
    else lbl.textContent = 'この並び・向きで保存';
    FT.$('everyrow').style.display = mode === 'every' ? '' : 'none';
    if (mode === 'every') lbl.textContent = 'Nページずつに分割（ZIP）';
  }

  function cardHTML(p, i) {
    return '<div class="cvwrap"></div>' +
      '<div class="no"><span>' + (i + 1) + '</span>' +
      (p.orig + 1 !== i + 1 || p.rot ? '<span class="tag">元' + (p.orig + 1) + (p.rot ? '・' + p.rot + '°' : '') + '</span>' : '') +
      '</div>' +
      '<div class="pops">' +
      '<button class="iconbtn" data-a="rl" title="左に回転">' + FT.icon('rotL') + '</button>' +
      '<button class="iconbtn" data-a="rr" title="右に回転">' + FT.icon('rotR') + '</button>' +
      '<button class="iconbtn del" data-a="rm" title="このページを消す">' + FT.icon('del') + '</button>' +
      '</div>';
  }

  function render() {
    grid.innerHTML = '';
    pages.forEach(function (p, i) {
      var c = FT.el('div', 'pcard');
      c.setAttribute('draggable', 'true');
      c.setAttribute('data-idx', i);
      c.setAttribute('aria-pressed', p.sel ? 'true' : 'false');
      c.setAttribute('role', 'button');
      c.setAttribute('tabindex', '0');
      c.innerHTML = cardHTML(p, i);
      var wrap = c.querySelector('.cvwrap');
      if (p.cv) {
        wrap.appendChild(p.cv);
        p.cv.style.transform = 'rotate(' + p.rot + 'deg)' + (p.rot % 180 ? ' scale(.707)' : '');
      } else {
        wrap.appendChild(FT.el('div', 'pskel'));
      }
      grid.appendChild(c);
    });
    sync();
  }

  grid.addEventListener('click', function (e) {
    var card = e.target.closest('.pcard'); if (!card) return;
    var i = parseInt(card.getAttribute('data-idx'), 10);
    var b = e.target.closest('button[data-a]');
    if (b) {
      var a = b.getAttribute('data-a');
      if (a === 'rm') pages.splice(i, 1);
      else if (a === 'rr') pages[i].rot = (pages[i].rot + 90) % 360;
      else if (a === 'rl') pages[i].rot = (pages[i].rot + 270) % 360;
      render();
      return;
    }
    pages[i].sel = !pages[i].sel;
    card.setAttribute('aria-pressed', pages[i].sel ? 'true' : 'false');
    sync();
  });
  grid.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    var card = e.target.closest('.pcard'); if (!card) return;
    e.preventDefault(); card.click();
  });

  FT.sortable(grid, '.pcard', function (order) {
    pages = order.map(function (i) { return pages[i]; });
    render();
  });

  function load(list) {
    var file = list[0];
    FT.msg('msg'); FT.prog('prog', 0);
    FT.readBuf(file).then(function (buf) {
      return FT.openPdf(buf).then(function (doc) {
        src = { name: file.name, size: file.size, buf: buf, numPages: doc.numPages };
        pages = [];
        for (var i = 0; i < doc.numPages; i++) pages.push({ orig: i, rot: 0, sel: false, cv: null });
        render();
        /* サムネイルは順に差し込む（大きいPDFでも操作を待たせない） */
        var chain = Promise.resolve();
        for (var k = 1; k <= doc.numPages; k++) {
          (function (n) {
            chain = chain.then(function () {
              return doc.getPage(n).then(function (pg) {
                return FT.renderPage(pg, 120).then(function (cv) {
                  var slot = pages.filter(function (p) { return p.orig === n - 1; })[0];
                  if (slot) {
                    slot.cv = cv;
                    var card = grid.querySelector('.pcard[data-idx="' + pages.indexOf(slot) + '"] .cvwrap');
                    if (card) {
                      card.innerHTML = '';
                      card.appendChild(cv);
                      cv.style.transform = 'rotate(' + slot.rot + 'deg)' + (slot.rot % 180 ? ' scale(.707)' : '');
                    }
                  }
                  FT.prog('prog', n / doc.numPages);
                });
              });
            });
          })(k);
        }
        return chain;
      });
    }).then(function () {
      setTimeout(function () { FT.prog('prog', null); }, 600);
    }).catch(function (e) {
      FT.prog('prog', null);
      FT.msg('msg', 'err', FT.explain(e));
    });
  }

  FT.dropzone('drop', {
    accept: ['pdf'], multiple: false, onFiles: load,
    onReject: function (n) { FT.msg('msg', 'err', 'PDFファイルを選んでください：' + n.join('、')); }
  });

  FT.$('mode').addEventListener('change', sync);
  FT.$('selall').addEventListener('click', function () {
    var all = selCount() === pages.length;
    pages.forEach(function (p) { p.sel = !all; });
    render();
  });
  FT.$('selodd').addEventListener('click', function () {
    pages.forEach(function (p, i) { p.sel = i % 2 === 0; }); render();
  });
  FT.$('seleven').addEventListener('click', function () {
    pages.forEach(function (p, i) { p.sel = i % 2 === 1; }); render();
  });
  FT.$('applyrange').addEventListener('click', function () {
    var ids = FT.parseRanges(FT.$('range').value, pages.length);
    if (!ids.length) { FT.msg('msg', 'err', 'ページ番号を読み取れませんでした。「1,3,5-8」のように入力してください。'); return; }
    FT.msg('msg');
    pages.forEach(function (p, i) { p.sel = ids.indexOf(i) >= 0; });
    render();
  });
  FT.$('rotall').addEventListener('click', function () {
    var tgt = selCount() ? pages.filter(function (p) { return p.sel; }) : pages;
    tgt.forEach(function (p) { p.rot = (p.rot + 90) % 360; });
    render();
  });
  /* 元の状態に戻す（サムネイルは再利用して再読込しない） */
  FT.$('reset').addEventListener('click', function () {
    if (!src) return;
    var keep = {};
    pages.forEach(function (p) { if (p.cv && keep[p.orig] === undefined) keep[p.orig] = p.cv; });
    pages = [];
    for (var i = 0; i < src.numPages; i++) pages.push({ orig: i, rot: 0, sel: false, cv: keep[i] || null });
    FT.msg('msg'); render();
  });

  /* 指定の並び・回転で新しいPDFを作る */
  function build(indices) {
    var L = FT.pdflib();
    return FT.loadPdfLib(src.buf).then(function (doc) {
      return L.PDFDocument.create().then(function (out) {
        var origs = indices.map(function (i) { return pages[i].orig; });
        return out.copyPages(doc, origs).then(function (copied) {
          copied.forEach(function (pg, k) {
            var rot = pages[indices[k]].rot;
            if (rot) {
              var cur = pg.getRotation().angle || 0;
              pg.setRotation(L.degrees((cur + rot) % 360));
            }
            out.addPage(pg);
          });
          out.setProducer('Free BizDoc'); out.setCreator('Free BizDoc');
          return out.save();
        });
      });
    });
  }

  runEl.addEventListener('click', function () {
    if (busy || !src) return;
    var mode = FT.$('mode').value;
    busy = true; sync(); FT.msg('msg'); FT.prog('prog', .1);
    var stem = FT.stem(src.name);

    var job;
    if (mode === 'extract' || mode === 'remove' || mode === 'order') {
      var idx = [];
      pages.forEach(function (p, i) {
        if (mode === 'order') idx.push(i);
        else if (mode === 'extract' && p.sel) idx.push(i);
        else if (mode === 'remove' && !p.sel) idx.push(i);
      });
      job = build(idx).then(function (bytes) {
        var blob = new Blob([bytes], { type: 'application/pdf' });
        var suf = mode === 'extract' ? '_抽出' : (mode === 'remove' ? '_削除後' : '_編集後');
        FT.download(blob, stem + suf + '.pdf');
        return { n: idx.length, size: blob.size, zip: false };
      });
    } else {
      var per = mode === 'each' ? 1 : Math.max(1, parseInt(FT.$('per').value, 10) || 1);
      var groups = [];
      for (var i = 0; i < pages.length; i += per) {
        groups.push(pages.map(function (_, k) { return k; }).slice(i, i + per));
      }
      var zip = new JSZip();
      var chain = Promise.resolve();
      groups.forEach(function (g, gi) {
        chain = chain.then(function () {
          return build(g).then(function (bytes) {
            var from = g[0] + 1, to = g[g.length - 1] + 1;
            var nm = stem + '_' + (from === to ? ('p' + from) : ('p' + from + '-' + to)) + '.pdf';
            zip.file(FT.safeName(nm), bytes);
            FT.prog('prog', .1 + .8 * (gi + 1) / groups.length);
            return FT.yield();
          });
        });
      });
      job = chain.then(function () {
        return zip.generateAsync({ type: 'blob', compression: 'STORE' });
      }).then(function (blob) {
        FT.download(blob, stem + '_分割' + groups.length + '件.zip');
        return { n: groups.length, size: blob.size, zip: true };
      });
    }

    job.then(function (r) {
      FT.prog('prog', 1);
      FT.msg('msg', 'ok', r.zip
        ? '<b>' + r.n + '個のPDFに分割しました。</b>ZIP（' + FT.bytes(r.size) + '）をダウンロードしました。'
        : '<b>保存しました。</b>' + r.n + 'ページ・' + FT.bytes(r.size) + 'のPDFをダウンロードしました。');
    }).catch(function (e) {
      FT.msg('msg', 'err', '処理できませんでした：' + FT.explain(e));
    }).then(function () {
      busy = false; sync();
      setTimeout(function () { FT.prog('prog', null); }, 900);
    });
  });

  sync();
})();
