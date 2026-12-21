/* PDFに電子印鑑・手書き署名を押す。
   印影は Free BizDoc の電子印鑑ジェネレータ（localStorage: free_seal）か、画像アップロード、
   またはその場で手書きした署名を使う。配置はドラッグ＆リサイズ。すべてブラウザ内で完結。 */
(function () {
  'use strict';

  var doc = null, srcName = '', srcBuf = null;
  var pageNo = 1, numPages = 0;
  var view = { cv: null, vw: 0, vh: 0, k: 1, rot: 0, W: 0, H: 0 };
  var marks = [];      // {page, nx, ny, nw, nh, url, el}  位置はビュー正規化(0-1, 左上原点)
  var current = null;  // 押す素材 dataURL
  var busy = false;

  var sheet = FT.$('sheet'), emptyEl = FT.$('empty'), workEl = FT.$('work'), runEl = FT.$('run');

  /* ================= PDF 読み込み ================= */
  function load(list) {
    var file = list[0];
    FT.msg('msg'); FT.prog('prog', .2);
    FT.readBuf(file).then(function (buf) {
      srcBuf = buf; srcName = file.name;
      return FT.openPdf(buf);
    }).then(function (d) {
      doc = d; numPages = d.numPages; pageNo = 1; marks = [];
      emptyEl.style.display = 'none';
      workEl.style.display = '';
      return showPage(1);
    }).then(function () {
      FT.prog('prog', null);
    }).catch(function (e) {
      FT.prog('prog', null);
      FT.msg('msg', 'err', FT.explain(e));
    });
  }

  function showPage(n) {
    pageNo = n;
    return doc.getPage(n).then(function (pg) {
      var rot = (pg.rotate || 0) % 360;
      var vp1 = pg.getViewport({ scale: 1 });        // 回転適用後の表示サイズ(pt)
      var maxW = Math.min(sheet.parentNode.clientWidth - 8, 820);
      var k = Math.min(maxW / vp1.width, 1.6);        // 画面上の倍率 (css px / pt)
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      var vp = pg.getViewport({ scale: k * dpr });
      var cv = document.createElement('canvas');
      cv.width = Math.round(vp.width); cv.height = Math.round(vp.height);
      cv.style.width = Math.round(vp.width / dpr) + 'px';
      cv.style.height = Math.round(vp.height / dpr) + 'px';
      return pg.render({ canvasContext: cv.getContext('2d', { alpha: false }), viewport: vp })
        .promise.then(function () {
          /* 回転前のメディアサイズ */
          var un = pg.getViewport({ scale: 1, rotation: 0 });
          view = {
            cv: cv, vw: vp1.width, vh: vp1.height, k: k, rot: rot,
            W: un.width, H: un.height
          };
          sheet.innerHTML = '';
          sheet.style.width = cv.style.width;
          sheet.style.height = cv.style.height;
          sheet.appendChild(cv);
          marks.forEach(function (m) { if (m.page === pageNo) mount(m); });
          FT.$('pgno').textContent = pageNo + ' / ' + numPages;
          FT.$('prev').disabled = pageNo <= 1;
          FT.$('next').disabled = pageNo >= numPages;
          sync();
        });
    });
  }

  /* ================= 素材（印影・署名） ================= */
  function setCurrent(url, label) {
    current = url;
    var pv = FT.$('preview');
    pv.innerHTML = '<img src="' + url + '" alt="" style="max-width:76px;max-height:76px;display:block">';
    FT.$('curlabel').textContent = label;
    FT.$('place').disabled = !doc;
    sync();
  }

  /* 電子印鑑ジェネレータで作った印影 */
  (function initSeal() {
    var seal = null;
    try { seal = localStorage.getItem('free_seal'); } catch (e) { }
    var btn = FT.$('useseal');
    if (seal) {
      btn.disabled = false;
      btn.addEventListener('click', function () { setCurrent(seal, '保存済みの印影'); });
      FT.$('sealnote').innerHTML = '電子印鑑ジェネレータで作った印影が見つかりました。' +
        '<a href="/inkan">作り直す</a>';
      setCurrent(seal, '保存済みの印影');
    } else {
      btn.disabled = true;
      FT.$('sealnote').innerHTML = '保存済みの印影はありません。' +
        '<a href="/inkan">電子印鑑ジェネレータ</a>で作って「保存」すると、ここから呼び出せます。';
    }
  })();

  /* 画像アップロード */
  FT.$('sealfile').addEventListener('change', function () {
    var f = this.files && this.files[0]; if (!f) return;
    FT.fileToDataURL(f).then(function (u) { setCurrent(u, f.name); });
    this.value = '';
  });

  /* 手書き署名パッド */
  (function initPad() {
    var cv = FT.$('pad'), cx = cv.getContext('2d');
    var dpr = Math.min(window.devicePixelRatio || 1, 2);
    var drawing = false, last = null, dirty = false;

    function fit() {
      var w = cv.clientWidth || 460, h = 150;
      cv.width = Math.round(w * dpr); cv.height = Math.round(h * dpr);
      cv.style.height = h + 'px';
      cx.setTransform(dpr, 0, 0, dpr, 0, 0);
      cx.lineCap = 'round'; cx.lineJoin = 'round';
      cx.clearRect(0, 0, w, h);
      dirty = false;
    }
    fit();
    window.addEventListener('resize', function () { if (!dirty) fit(); });

    function pos(e) {
      var r = cv.getBoundingClientRect();
      return { x: e.clientX - r.left, y: e.clientY - r.top };
    }
    cv.addEventListener('pointerdown', function (e) {
      cv.setPointerCapture(e.pointerId);
      drawing = true; dirty = true; last = pos(e);
    });
    cv.addEventListener('pointermove', function (e) {
      if (!drawing) return;
      var p = pos(e);
      cx.strokeStyle = FT.$('sigcolor').value;
      cx.lineWidth = parseFloat(FT.$('sigwidth').value);
      cx.beginPath(); cx.moveTo(last.x, last.y); cx.lineTo(p.x, p.y); cx.stroke();
      last = p;
    });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(function (ev) {
      cv.addEventListener(ev, function () { drawing = false; });
    });

    FT.$('padclear').addEventListener('click', fit);
    FT.$('paduse').addEventListener('click', function () {
      if (!dirty) { FT.msg('msg', 'err', '署名欄に何も書かれていません。'); return; }
      /* 余白を切り詰めて透過PNGに */
      var w = cv.width, h = cv.height, d = cx.getImageData(0, 0, w, h).data;
      var x0 = w, y0 = h, x1 = 0, y1 = 0;
      for (var y = 0; y < h; y++) for (var x = 0; x < w; x++) {
        if (d[(y * w + x) * 4 + 3] > 8) {
          if (x < x0) x0 = x; if (x > x1) x1 = x;
          if (y < y0) y0 = y; if (y > y1) y1 = y;
        }
      }
      if (x1 < x0) { FT.msg('msg', 'err', '署名欄に何も書かれていません。'); return; }
      var pad = Math.round(6 * dpr);
      x0 = Math.max(0, x0 - pad); y0 = Math.max(0, y0 - pad);
      x1 = Math.min(w - 1, x1 + pad); y1 = Math.min(h - 1, y1 + pad);
      var out = document.createElement('canvas');
      out.width = x1 - x0 + 1; out.height = y1 - y0 + 1;
      out.getContext('2d').drawImage(cv, x0, y0, out.width, out.height, 0, 0, out.width, out.height);
      FT.msg('msg');
      setCurrent(out.toDataURL('image/png'), '手書き署名');
    });
  })();

  /* ================= 配置（ドラッグ・リサイズ） ================= */
  function mount(m) {
    var el = FT.el('div', 'stamp');
    el.innerHTML = '<img src="' + m.url + '" alt=""><span class="rm" title="削除">×</span><span class="hdl" title="大きさを変える"></span>';
    el.style.left = (m.nx * 100) + '%';
    el.style.top = (m.ny * 100) + '%';
    el.style.width = (m.nw * 100) + '%';
    el.style.height = (m.nh * 100) + '%';
    sheet.appendChild(el);
    m.el = el;

    function select() {
      sheet.querySelectorAll('.stamp.sel').forEach(function (n) { n.classList.remove('sel'); });
      el.classList.add('sel');
    }
    el.addEventListener('pointerdown', function (e) {
      if (e.target.classList.contains('rm') || e.target.classList.contains('hdl')) return;
      select();
      var r = sheet.getBoundingClientRect();
      var ox = e.clientX - r.left - m.nx * r.width;
      var oy = e.clientY - r.top - m.ny * r.height;
      el.setPointerCapture(e.pointerId);
      function mv(ev) {
        var nx = (ev.clientX - r.left - ox) / r.width;
        var ny = (ev.clientY - r.top - oy) / r.height;
        m.nx = Math.max(0, Math.min(1 - m.nw, nx));
        m.ny = Math.max(0, Math.min(1 - m.nh, ny));
        el.style.left = (m.nx * 100) + '%'; el.style.top = (m.ny * 100) + '%';
      }
      function up() {
        el.removeEventListener('pointermove', mv);
        el.removeEventListener('pointerup', up);
      }
      el.addEventListener('pointermove', mv);
      el.addEventListener('pointerup', up);
      e.preventDefault();
    });

    el.querySelector('.hdl').addEventListener('pointerdown', function (e) {
      e.stopPropagation(); select();
      var r = sheet.getBoundingClientRect();
      var ratio = m.nh / m.nw;
      var h = e.target; h.setPointerCapture(e.pointerId);
      function mv(ev) {
        var nw = (ev.clientX - r.left) / r.width - m.nx;
        nw = Math.max(.02, Math.min(1 - m.nx, nw));
        var nh = nw * ratio;
        if (m.ny + nh > 1) { nh = 1 - m.ny; nw = nh / ratio; }
        m.nw = nw; m.nh = nh;
        el.style.width = (nw * 100) + '%'; el.style.height = (nh * 100) + '%';
      }
      function up() { h.removeEventListener('pointermove', mv); h.removeEventListener('pointerup', up); }
      h.addEventListener('pointermove', mv);
      h.addEventListener('pointerup', up);
      e.preventDefault();
    });

    el.querySelector('.rm').addEventListener('click', function (e) {
      e.stopPropagation();
      marks.splice(marks.indexOf(m), 1);
      el.remove(); sync();
    });
  }

  FT.$('place').addEventListener('click', function () {
    if (!current || !doc) return;
    FT.loadImage(current).then(function (im) {
      var mmW = parseFloat(FT.$('size').value) || 20;         // 実寸(mm)
      var ptW = mmW * 72 / 25.4;
      var nw = Math.min(.9, ptW / view.vw);
      var nh = nw * (im.naturalHeight / im.naturalWidth) * (view.vw / view.vh);
      if (nh > .9) { nh = .9; nw = nh * (view.vh / view.vw) * (im.naturalWidth / im.naturalHeight); }
      var m = {
        page: pageNo, url: current,
        nx: Math.max(0, Math.min(1 - nw, .68)), ny: Math.max(0, Math.min(1 - nh, .14)),
        nw: nw, nh: nh
      };
      marks.push(m); mount(m); sync();
      m.el.classList.add('sel');
    });
  });

  FT.$('prev').addEventListener('click', function () { if (pageNo > 1) showPage(pageNo - 1); });
  FT.$('next').addEventListener('click', function () { if (pageNo < numPages) showPage(pageNo + 1); });
  FT.$('clearmarks').addEventListener('click', function () {
    marks.forEach(function (m) { if (m.el) m.el.remove(); });
    marks = []; sync();
  });

  function sync() {
    var n = marks.length;
    FT.$('cnt').innerHTML = n ? '<b>' + n + '</b> か所に配置ずみ' : 'まだ配置されていません';
    runEl.disabled = busy || !n;
    FT.$('runlabel').textContent = n ? n + 'か所に押してPDFを保存' : '印影・署名を配置してください';
    FT.$('clearmarks').disabled = !n;
    FT.$('place').disabled = !current || !doc;
  }

  /* ================= 書き出し ================= */
  /* ビュー座標(左上原点, pt) → PDFユーザー空間。ページの /Rotate を考慮する。 */
  function mapRect(rot, W, H, x1, y1, w, h) {
    rot = ((rot % 360) + 360) % 360;
    if (rot === 90) return { x: y1 + h, y: x1, rotate: 90 };
    if (rot === 180) return { x: W - x1, y: y1 + h, rotate: 180 };
    if (rot === 270) return { x: W - y1 - h, y: H - x1, rotate: 270 };
    return { x: x1, y: H - y1 - h, rotate: 0 };
  }

  runEl.addEventListener('click', function () {
    if (busy || !marks.length) return;
    busy = true; sync(); FT.msg('msg'); FT.prog('prog', .1);

    var L = FT.pdflib();
    var cache = {};

    FT.loadPdfLib(srcBuf).then(function (out) {
      var pgs = out.getPages();
      var chain = Promise.resolve();

      marks.forEach(function (m, i) {
        chain = chain.then(function () {
          var p = pgs[m.page - 1];
          if (!p) return;
          var rot = ((p.getRotation().angle || 0) % 360 + 360) % 360;
          var sz = p.getSize();                       // 回転前のメディアサイズ
          var vw = rot % 180 ? sz.height : sz.width;  // 表示上のサイズ
          var vh = rot % 180 ? sz.width : sz.height;
          var x1 = m.nx * vw, y1 = m.ny * vh, w = m.nw * vw, h = m.nh * vh;
          var pos = mapRect(rot, sz.width, sz.height, x1, y1, w, h);

          var key = m.url;
          var get = cache[key] ? Promise.resolve(cache[key]) : (function () {
            var isPng = /^data:image\/png/i.test(m.url);
            return (isPng ? out.embedPng(m.url) : out.embedJpg(m.url))
              .catch(function () {
                /* data URL の種類が合わない場合は PNG に作り直してから埋め込む */
                return FT.loadImage(m.url).then(function (im) {
                  var cv = document.createElement('canvas');
                  cv.width = im.naturalWidth; cv.height = im.naturalHeight;
                  cv.getContext('2d').drawImage(im, 0, 0);
                  return out.embedPng(cv.toDataURL('image/png'));
                });
              })
              .then(function (e) { cache[key] = e; return e; });
          })();

          return get.then(function (emb) {
            p.drawImage(emb, {
              x: pos.x, y: pos.y, width: w, height: h,
              rotate: L.degrees(pos.rotate),
              opacity: parseFloat(FT.$('opacity').value) / 100
            });
            FT.prog('prog', .1 + .8 * (i + 1) / marks.length);
          });
        });
      });

      return chain.then(function () {
        out.setProducer('Free BizDoc'); out.setCreator('Free BizDoc');
        return out.save();
      });
    }).then(function (bytes) {
      FT.prog('prog', 1);
      var blob = new Blob([bytes], { type: 'application/pdf' });
      FT.download(blob, FT.stem(srcName) + '_押印.pdf');
      FT.msg('msg', 'ok', '<b>押印したPDFを保存しました。</b>' + marks.length + 'か所・' + FT.bytes(blob.size) +
        '。元のPDFはこの端末の中だけで処理され、サーバーには送信していません。');
    }).catch(function (e) {
      FT.msg('msg', 'err', '保存できませんでした：' + FT.explain(e));
    }).then(function () {
      busy = false; sync();
      setTimeout(function () { FT.prog('prog', null); }, 900);
    });
  });

  FT.dropzone('drop', {
    accept: ['pdf'], multiple: false, onFiles: load,
    onReject: function (n) { FT.msg('msg', 'err', 'PDFファイルを選んでください：' + n.join('、')); }
  });

  FT.$('opacity').addEventListener('input', function () {
    FT.$('opval').textContent = this.value + '%';
    sheet.querySelectorAll('.stamp img').forEach(function (im) { im.style.opacity = this.value / 100; }.bind(this));
  });

  sync();
})();
