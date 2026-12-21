/* PDF→画像（PNG/JPEG）。解像度を指定して全ページ、または選んだページだけ書き出す。ブラウザ内完結。 */
(function () {
  'use strict';
  var doc = null, srcName = '', pages = [], busy = false;

  var grid = FT.$('pgrid'), barEl = FT.$('ftbar'), emptyEl = FT.$('empty'),
    optEl = FT.$('opts'), runEl = FT.$('run');

  function selCount() { return pages.filter(function (p) { return p.sel; }).length; }

  function sync() {
    var has = !!doc;
    emptyEl.style.display = has ? 'none' : '';
    [barEl, grid, optEl].forEach(function (e) { e.style.display = has ? '' : 'none'; });
    if (!has) return;
    var n = selCount() || pages.length;
    FT.$('cnt').innerHTML = '<b>' + pages.length + '</b> ページ' +
      (selCount() ? '（<b>' + selCount() + '</b> ページ選択中）' : '（未選択＝全ページ）');
    runEl.disabled = busy;
    FT.$('runlabel').textContent = n === 1 ? '1ページを画像で保存' : n + 'ページを画像で保存（ZIP）';
    FT.$('qrow').style.display = FT.$('fmt').value === 'png' ? 'none' : '';
  }

  function render() {
    grid.innerHTML = '';
    pages.forEach(function (p, i) {
      var c = FT.el('div', 'pcard');
      c.setAttribute('data-idx', i);
      c.setAttribute('aria-pressed', p.sel ? 'true' : 'false');
      c.setAttribute('role', 'button');
      c.setAttribute('tabindex', '0');
      c.innerHTML = '<div class="cvwrap"></div><div class="no"><span>' + (i + 1) + '</span></div>';
      var wrap = c.querySelector('.cvwrap');
      wrap.appendChild(p.cv || FT.el('div', 'pskel'));
      grid.appendChild(c);
    });
    sync();
  }

  grid.addEventListener('click', function (e) {
    var card = e.target.closest('.pcard'); if (!card) return;
    var i = parseInt(card.getAttribute('data-idx'), 10);
    pages[i].sel = !pages[i].sel;
    card.setAttribute('aria-pressed', pages[i].sel ? 'true' : 'false');
    sync();
  });
  grid.addEventListener('keydown', function (e) {
    if (e.key !== 'Enter' && e.key !== ' ') return;
    var card = e.target.closest('.pcard'); if (!card) return;
    e.preventDefault(); card.click();
  });

  function load(list) {
    var file = list[0];
    FT.msg('msg'); FT.prog('prog', 0);
    FT.readBuf(file).then(function (buf) {
      return FT.openPdf(buf);
    }).then(function (d) {
      doc = d; srcName = file.name; pages = [];
      for (var i = 0; i < d.numPages; i++) pages.push({ no: i + 1, sel: false, cv: null });
      render();
      var chain = Promise.resolve();
      for (var k = 1; k <= d.numPages; k++) {
        (function (n) {
          chain = chain.then(function () {
            return d.getPage(n).then(function (pg) {
              return FT.renderPage(pg, 120).then(function (cv) {
                pages[n - 1].cv = cv;
                var slot = grid.querySelector('.pcard[data-idx="' + (n - 1) + '"] .cvwrap');
                if (slot) { slot.innerHTML = ''; slot.appendChild(cv); }
                FT.prog('prog', n / d.numPages);
              });
            });
          });
        })(k);
      }
      return chain;
    }).then(function () {
      setTimeout(function () { FT.prog('prog', null); }, 600);
    }).catch(function (e) {
      FT.prog('prog', null);
      FT.msg('msg', 'err', FT.explain(e));
    });
  }

  FT.dropzone('drop', {
    accept: ['pdf'], multiple: false, onFiles: load,
    onReject: function (n) {
      FT.msg('msg', 'err', 'PDFファイルを選んでください：' + n.join('、') +
        '<br>画像をPDFにしたい場合は <a href="/tools/image-to-pdf" style="color:inherit;text-decoration:underline">画像→PDF変換</a> をお使いください。');
    }
  });

  FT.$('selall').addEventListener('click', function () {
    var all = selCount() === pages.length;
    pages.forEach(function (p) { p.sel = !all; });
    render();
  });
  FT.$('fmt').addEventListener('change', sync);
  FT.$('q').addEventListener('input', function () {
    FT.$('qval').textContent = FT.$('q').value + '%';
  });

  runEl.addEventListener('click', function () {
    if (busy || !doc) return;
    busy = true; sync(); FT.msg('msg'); FT.prog('prog', 0);

    var fmt = FT.$('fmt').value;                               // png | jpeg
    var dpi = parseInt(FT.$('dpi').value, 10) || 150;
    var q = (parseInt(FT.$('q').value, 10) || 90) / 100;
    var mime = fmt === 'png' ? 'image/png' : 'image/jpeg';
    var ext = fmt === 'png' ? 'png' : 'jpg';
    var targets = pages.filter(function (p) { return p.sel; });
    if (!targets.length) targets = pages.slice();
    var stem = FT.stem(srcName);
    var pad = String(pages.length).length;

    var zip = targets.length > 1 ? new JSZip() : null;
    var single = null, totalBytes = 0;
    var chain = Promise.resolve();

    targets.forEach(function (p, i) {
      chain = chain.then(function () {
        return doc.getPage(p.no).then(function (pg) {
          var vp = pg.getViewport({ scale: dpi / 72 });
          var cv = document.createElement('canvas');
          cv.width = Math.max(1, Math.round(vp.width));
          cv.height = Math.max(1, Math.round(vp.height));
          var cx = cv.getContext('2d', { alpha: fmt === 'png' });
          if (fmt === 'jpeg') { cx.fillStyle = '#fff'; cx.fillRect(0, 0, cv.width, cv.height); }
          return pg.render({ canvasContext: cx, viewport: vp }).promise.then(function () {
            return FT.canvasToBlob(cv, mime, fmt === 'jpeg' ? q : undefined);
          }).then(function (blob) {
            totalBytes += blob.size;
            var nm = stem + '_p' + String(p.no).padStart(pad, '0') + '.' + ext;
            if (zip) zip.file(FT.safeName(nm), blob);
            else single = { blob: blob, name: nm };
            /* 大きなcanvasを早めに解放 */
            cv.width = cv.height = 0;
            FT.prog('prog', (i + 1) / (targets.length + (zip ? 1 : 0)));
            return FT.yield();
          });
        });
      });
    });

    chain.then(function () {
      if (!zip) { FT.download(single.blob, single.name); return; }
      return zip.generateAsync({ type: 'blob', compression: 'STORE' }).then(function (b) {
        FT.download(b, stem + '_画像' + targets.length + '枚.zip');
      });
    }).then(function () {
      FT.prog('prog', 1);
      FT.msg('msg', 'ok', '<b>書き出しました。</b>' + targets.length + '枚・合計' + FT.bytes(totalBytes) +
        '（' + dpi + 'dpi / ' + ext.toUpperCase() + '）。PDFはこの端末の中だけで処理され、サーバーには送信していません。');
    }).catch(function (e) {
      FT.msg('msg', 'err', '書き出せませんでした：' + FT.explain(e));
    }).then(function () {
      busy = false; sync();
      setTimeout(function () { FT.prog('prog', null); }, 900);
    });
  });

  sync();
})();
