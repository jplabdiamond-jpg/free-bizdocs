/* ファイルツール共通ライブラリ。
   処理はすべてブラウザ内で完結し、ファイルはサーバーへ送信しない。
   依存: /vendor/pdf-lib-1.17.1.min.js（書き出し）, /vendor/pdf-3.11.174.min.js（描画） */
(function (w) {
  'use strict';

  var FT = {};

  /* ========== 基本ユーティリティ ========== */
  FT.$ = function (id) { return document.getElementById(id); };
  FT.el = function (tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  };

  FT.bytes = function (n) {
    if (!n && n !== 0) return '';
    if (n < 1024) return n + ' B';
    if (n < 1024 * 1024) return (n / 1024).toFixed(0) + ' KB';
    return (n / 1048576).toFixed(n < 10485760 ? 2 : 1) + ' MB';
  };

  /* 拡張子を外す。日本語ファイル名もそのまま扱う。 */
  FT.stem = function (name) { return String(name || 'file').replace(/\.[^.\/\\]+$/, ''); };

  /* ダウンロード名に使えない文字だけ落とす（日本語は残す） */
  FT.safeName = function (s) {
    return String(s || 'file').replace(/[\\\/:*?"<>|]/g, '_').replace(/\s+/g, ' ').trim().slice(0, 120) || 'file';
  };

  FT.download = function (blob, name) {
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url; a.download = FT.safeName(name);
    document.body.appendChild(a); a.click();
    setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 1500);
  };

  /* 画面を固めずに重い処理を回すための譲渡 */
  FT.yield = function () {
    return new Promise(function (r) { setTimeout(r, 0); });
  };

  /* ========== メッセージ・進捗 ========== */
  FT.msg = function (idOrEl, kind, html) {
    var e = typeof idOrEl === 'string' ? FT.$(idOrEl) : idOrEl;
    if (!e) return;
    if (!kind) { e.className = 'msg'; e.innerHTML = ''; return; }
    e.className = 'msg on ' + kind;
    e.innerHTML = html;
  };

  FT.prog = function (idOrEl, ratio) {
    var e = typeof idOrEl === 'string' ? FT.$(idOrEl) : idOrEl;
    if (!e) return;
    var bar = e.querySelector('i');
    if (ratio == null) { e.classList.remove('on'); if (bar) bar.style.width = '0'; return; }
    e.classList.add('on');
    if (bar) bar.style.width = Math.max(0, Math.min(1, ratio)) * 100 + '%';
  };

  /* ========== アイコン（インラインSVG） ========== */
  var P = {
    up: '<path d="M12 16V4m0 0L7 9m5-5 5 5M4 17v2a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-2"/>',
    del: '<path d="M4 6h16M9 6V4h6v2m-8 0 1 14h8l1-14"/>',
    rotR: '<path d="M20 11a8 8 0 1 1-2.3-5.6M20 4v5h-5"/>',
    rotL: '<path d="M4 11a8 8 0 1 0 2.3-5.6M4 4v5h5"/>',
    up2: '<path d="M12 19V5m0 0-6 6m6-6 6 6"/>',
    dn2: '<path d="M12 5v14m0 0 6-6m-6 6-6-6"/>'
  };
  FT.icon = function (n) {
    return '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" ' +
      'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' + (P[n] || '') + '</svg>';
  };

  /* ========== ドロップゾーン ========== */
  /* opts: {accept:['pdf'], multiple:true, onFiles:function(FileList)} */
  FT.dropzone = function (zoneId, opts) {
    var zone = FT.$(zoneId);
    if (!zone) return;
    var input = zone.querySelector('input[type=file]');
    var exts = (opts.accept || []).map(function (s) { return s.toLowerCase(); });

    function filt(list) {
      var out = [], bad = [];
      for (var i = 0; i < list.length; i++) {
        var f = list[i];
        var m = /\.([^.]+)$/.exec(f.name || '');
        var ex = m ? m[1].toLowerCase() : '';
        if (!exts.length || exts.indexOf(ex) >= 0) out.push(f); else bad.push(f.name);
      }
      if (bad.length && opts.onReject) opts.onReject(bad);
      return out;
    }

    if (input) {
      input.addEventListener('change', function () {
        var fs = filt(input.files);
        if (fs.length) opts.onFiles(fs);
        input.value = '';
      });
    }

    ['dragenter', 'dragover'].forEach(function (ev) {
      zone.addEventListener(ev, function (e) { e.preventDefault(); e.stopPropagation(); zone.classList.add('over'); });
    });
    ['dragleave', 'drop'].forEach(function (ev) {
      zone.addEventListener(ev, function (e) {
        e.preventDefault(); e.stopPropagation();
        if (ev === 'dragleave' && zone.contains(e.relatedTarget)) return;
        zone.classList.remove('over');
      });
    });
    zone.addEventListener('drop', function (e) {
      var dt = e.dataTransfer; if (!dt || !dt.files) return;
      var fs = filt(dt.files);
      if (fs.length) opts.onFiles(fs);
    });

    /* ページ全体にドロップしても拾う（誤爆で離脱しないように） */
    if (opts.wholePage !== false) {
      ['dragover', 'drop'].forEach(function (ev) {
        w.addEventListener(ev, function (e) {
          if (zone.contains(e.target)) return;
          e.preventDefault();
          if (ev === 'drop' && e.dataTransfer && e.dataTransfer.files) {
            var fs = filt(e.dataTransfer.files);
            if (fs.length) opts.onFiles(fs);
          }
        });
      });
    }
  };

  /* ========== PDF 読み込み ========== */
  var pdfjsReady = false;
  FT.pdfjs = function () {
    var lib = w['pdfjsLib'];
    if (!lib) throw new Error('pdf.js が読み込まれていません');
    if (!pdfjsReady) {
      lib.GlobalWorkerOptions.workerSrc = '/vendor/pdf.worker-3.11.174.min.js';
      pdfjsReady = true;
    }
    return lib;
  };

  FT.readBuf = function (file) {
    return new Promise(function (res, rej) {
      var r = new FileReader();
      r.onload = function () { res(r.result); };
      r.onerror = function () { rej(new Error('ファイルを読み込めませんでした: ' + file.name)); };
      r.readAsArrayBuffer(file);
    });
  };

  /* pdf.js で開く。パスワード付きは判別してわかりやすく返す。 */
  FT.openPdf = function (buf) {
    var lib = FT.pdfjs();
    /* pdf.js は渡した ArrayBuffer を破棄するため、常に複製を渡す */
    var task = lib.getDocument({
      data: buf.slice(0),
      cMapUrl: '/vendor/cmaps/',
      cMapPacked: true,
      isEvalSupported: false
    });
    return task.promise.catch(function (e) {
      if (e && (e.name === 'PasswordException' || /password/i.test(e.message || ''))) {
        throw new Error('PASSWORD');
      }
      throw new Error('PDFとして読み取れませんでした。ファイルが壊れている可能性があります。');
    });
  };

  /* ページを canvas に描画（maxW は CSS px 相当の長辺） */
  FT.renderPage = function (page, maxW, scaleHint) {
    var vp1 = page.getViewport({ scale: 1 });
    var dpr = Math.min(w.devicePixelRatio || 1, 2);
    var scale = scaleHint || (maxW / Math.max(vp1.width, vp1.height / 1.414));
    var vp = page.getViewport({ scale: scale * dpr });
    var cv = document.createElement('canvas');
    cv.width = Math.max(1, Math.round(vp.width));
    cv.height = Math.max(1, Math.round(vp.height));
    cv.style.width = Math.round(vp.width / dpr) + 'px';
    cv.style.height = Math.round(vp.height / dpr) + 'px';
    return page.render({ canvasContext: cv.getContext('2d', { alpha: false }), viewport: vp })
      .promise.then(function () { return cv; });
  };

  /* ========== pdf-lib ========== */
  FT.pdflib = function () {
    var L = w['PDFLib'];
    if (!L) throw new Error('pdf-lib が読み込まれていません');
    return L;
  };

  /* 暗号化PDFも読み込みだけは試みる（pdf-lib は書き出し時に暗号化できない） */
  FT.loadPdfLib = function (buf) {
    return FT.pdflib().PDFDocument.load(buf.slice(0), { ignoreEncryption: true });
  };

  /* ========== 並べ替え（ドラッグ＆ドロップ） ========== */
  /* list: 親要素。item に data-idx を持たせる。onMove(from,to) を呼ぶ。 */
  FT.sortable = function (list, itemSel, onMove) {
    var dragEl = null;
    list.addEventListener('dragstart', function (e) {
      var it = e.target.closest(itemSel);
      if (!it) return;
      dragEl = it; it.classList.add('dragging');
      try { e.dataTransfer.effectAllowed = 'move'; e.dataTransfer.setData('text/plain', ''); } catch (_) { }
    });
    list.addEventListener('dragend', function () {
      if (dragEl) dragEl.classList.remove('dragging');
      dragEl = null;
    });
    list.addEventListener('dragover', function (e) {
      if (!dragEl) return;
      e.preventDefault();
      var over = e.target.closest(itemSel);
      if (!over || over === dragEl) return;
      var r = over.getBoundingClientRect();
      var horiz = list.classList.contains('pgrid');
      var after = horiz ? (e.clientX - r.left) > r.width / 2 : (e.clientY - r.top) > r.height / 2;
      over.parentNode.insertBefore(dragEl, after ? over.nextSibling : over);
    });
    list.addEventListener('drop', function (e) {
      if (!dragEl) return;
      e.preventDefault();
      var order = [].slice.call(list.querySelectorAll(itemSel)).map(function (n) {
        return parseInt(n.getAttribute('data-idx'), 10);
      });
      onMove(order);
    });
  };

  /* ========== ページ番号の指定文字列をパース ========== */
  /* "1,3,5-8" → [0,2,4,5,6,7]（0始まり）。total を超えるものは落とす。 */
  FT.parseRanges = function (str, total) {
    var out = [], seen = {};
    String(str || '').split(/[,、\s]+/).forEach(function (tk) {
      if (!tk) return;
      var m = /^(\d+)\s*[-–~〜]\s*(\d+)$/.exec(tk);
      if (m) {
        var a = parseInt(m[1], 10), b = parseInt(m[2], 10);
        if (a > b) { var t = a; a = b; b = t; }
        for (var i = a; i <= b; i++) if (i >= 1 && i <= total && !seen[i]) { seen[i] = 1; out.push(i - 1); }
        return;
      }
      var n = parseInt(tk, 10);
      if (n >= 1 && n <= total && !seen[n]) { seen[n] = 1; out.push(n - 1); }
    });
    return out;
  };

  /* ========== 画像ヘルパー ========== */
  FT.loadImage = function (src) {
    return new Promise(function (res, rej) {
      var im = new Image();
      im.onload = function () { res(im); };
      im.onerror = function () { rej(new Error('画像を読み込めませんでした')); };
      im.src = src;
    });
  };

  FT.fileToDataURL = function (file) {
    return new Promise(function (res, rej) {
      var r = new FileReader();
      r.onload = function () { res(r.result); };
      r.onerror = function () { rej(new Error('読み込みに失敗しました: ' + file.name)); };
      r.readAsDataURL(file);
    });
  };

  FT.canvasToBlob = function (cv, type, q) {
    return new Promise(function (res, rej) {
      cv.toBlob(function (b) {
        if (b) res(b); else rej(new Error('画像の書き出しに失敗しました'));
      }, type, q);
    });
  };

  /* ========== 共通エラー表示 ========== */
  FT.explain = function (e) {
    var m = (e && e.message) || String(e);
    if (m === 'PASSWORD') {
      return 'このPDFはパスワードで保護されています。保護を解除したファイルでお試しください。';
    }
    if (/Invalid PDF|No PDF header|FormatError/i.test(m)) {
      return 'PDFとして読み取れませんでした。拡張子がPDFでも中身が別形式の場合があります。';
    }
    if (/out of memory|Array buffer allocation|Maximum call stack/i.test(m)) {
      return 'ファイルが大きすぎて処理できませんでした。ページ数を分けてお試しください。';
    }
    return m;
  };

  w.FT = FT;
})(window);
