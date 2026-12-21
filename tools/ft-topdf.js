/* 画像→PDF。JPG/PNGを並べ替えて1つのPDFに。用紙サイズ・向き・余白を指定可。ブラウザ内完結。 */
(function () {
  'use strict';
  var imgs = [];  // {file,name,size,url,w,h,type}
  var busy = false;

  var listEl = FT.$('flist'), barEl = FT.$('ftbar'), emptyEl = FT.$('empty'),
    optEl = FT.$('opts'), runEl = FT.$('run');

  /* 用紙サイズ（pt, 1pt = 1/72inch） */
  var PAPER = {
    a4: [595.28, 841.89], b5: [498.90, 708.66], a3: [841.89, 1190.55],
    letter: [612, 792], a5: [419.53, 595.28]
  };

  function sync() {
    var has = imgs.length > 0;
    emptyEl.style.display = has ? 'none' : '';
    [barEl, listEl, optEl].forEach(function (e) { e.style.display = has ? '' : 'none'; });
    runEl.disabled = busy || !has;
    FT.$('cnt').innerHTML = '<b>' + imgs.length + '</b> 枚';
    FT.$('runlabel').textContent = has ? imgs.length + '枚をPDFにしてダウンロード' : '画像を追加してください';
    FT.$('marginrow').style.display = FT.$('fit').value === 'paper' ? '' : 'none';
  }

  function render() {
    listEl.innerHTML = '';
    imgs.forEach(function (im, i) {
      var it = FT.el('div', 'fitem');
      it.setAttribute('draggable', 'true');
      it.setAttribute('data-idx', i);
      it.innerHTML =
        '<span class="grip" title="ドラッグで並べ替え">⣿</span>' +
        '<img class="th" alt="" src="' + im.url + '">' +
        '<div class="meta"><div class="nm"></div>' +
        '<div class="sub">' + im.w + '×' + im.h + 'px・' + FT.bytes(im.size) + '</div></div>' +
        '<div class="ops">' +
        '<button class="iconbtn" data-a="up" title="上へ"' + (i === 0 ? ' disabled' : '') + '>' + FT.icon('up2') + '</button>' +
        '<button class="iconbtn" data-a="dn" title="下へ"' + (i === imgs.length - 1 ? ' disabled' : '') + '>' + FT.icon('dn2') + '</button>' +
        '<button class="iconbtn del" data-a="rm" title="削除">' + FT.icon('del') + '</button>' +
        '</div>';
      it.querySelector('.nm').textContent = im.name;
      listEl.appendChild(it);
    });
    sync();
  }

  listEl.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-a]'); if (!b) return;
    var i = parseInt(b.closest('.fitem').getAttribute('data-idx'), 10);
    var a = b.getAttribute('data-a');
    if (a === 'rm') { URL.revokeObjectURL(imgs[i].url); imgs.splice(i, 1); }
    else if (a === 'up' && i > 0) imgs.splice(i - 1, 0, imgs.splice(i, 1)[0]);
    else if (a === 'dn' && i < imgs.length - 1) imgs.splice(i + 1, 0, imgs.splice(i, 1)[0]);
    render();
  });

  FT.sortable(listEl, '.fitem', function (order) {
    imgs = order.map(function (i) { return imgs[i]; });
    render();
  });

  function add(list) {
    FT.msg('msg');
    var jobs = [].slice.call(list).map(function (file) {
      var url = URL.createObjectURL(file);
      return FT.loadImage(url).then(function (im) {
        return {
          file: file, name: file.name, size: file.size, url: url,
          w: im.naturalWidth, h: im.naturalHeight, type: file.type
        };
      }).catch(function () {
        URL.revokeObjectURL(url);
        return { error: file.name };
      });
    });
    Promise.all(jobs).then(function (res) {
      var errs = [];
      res.forEach(function (r) { if (r.error) errs.push(r.error); else imgs.push(r); });
      if (errs.length) FT.msg('msg', 'err', '<b>読み込めなかった画像</b>：' + errs.join('、'));
      render();
    });
  }

  FT.dropzone('drop', {
    accept: ['jpg', 'jpeg', 'png', 'webp', 'gif', 'bmp'], multiple: true, onFiles: add,
    onReject: function (n) {
      FT.msg('msg', 'err', 'この形式は読み込めません：' + n.join('、') +
        '<br>iPhoneのHEIC写真は、iPhoneの「設定 → カメラ → フォーマット → 互換性優先」でJPEG保存にするか、共有時にJPEGへ変換してください。' +
        'PDF同士をまとめるなら <a href="/tools/pdf-merge" style="color:inherit;text-decoration:underline">PDF結合</a> をお使いください。');
    }
  });

  FT.$('clear').addEventListener('click', function () {
    imgs.forEach(function (i) { URL.revokeObjectURL(i.url); });
    imgs = []; FT.msg('msg'); render();
  });
  FT.$('byname').addEventListener('click', function () {
    imgs.sort(function (a, b) { return a.name.localeCompare(b.name, 'ja', { numeric: true }); });
    render();
  });
  FT.$('fit').addEventListener('change', sync);

  /* 画像を PDF に埋め込める形（JPEG/PNG）へ。WebP等はcanvasでJPEGに変換。 */
  function toEmbeddable(im) {
    var t = (im.type || '').toLowerCase();
    if (t === 'image/jpeg' || t === 'image/png') {
      return FT.readBuf(im.file).then(function (buf) {
        return { buf: buf, kind: t === 'image/jpeg' ? 'jpg' : 'png' };
      });
    }
    return FT.loadImage(im.url).then(function (el) {
      var cv = document.createElement('canvas');
      cv.width = im.w; cv.height = im.h;
      var cx = cv.getContext('2d');
      cx.fillStyle = '#fff'; cx.fillRect(0, 0, cv.width, cv.height);
      cx.drawImage(el, 0, 0);
      return FT.canvasToBlob(cv, 'image/jpeg', .92).then(function (b) {
        return b.arrayBuffer().then(function (buf) { return { buf: buf, kind: 'jpg' }; });
      });
    });
  }

  runEl.addEventListener('click', function () {
    if (busy || !imgs.length) return;
    busy = true; sync(); FT.msg('msg'); FT.prog('prog', 0);

    var L = FT.pdflib();
    var fit = FT.$('fit').value;              // paper | image
    var paper = FT.$('paper').value;          // a4 ...
    var orient = FT.$('orient').value;        // auto | portrait | landscape
    var mm = parseFloat(FT.$('margin').value) || 0;
    var mpt = mm * 72 / 25.4;

    L.PDFDocument.create().then(function (out) {
      var chain = Promise.resolve();
      imgs.forEach(function (im, i) {
        chain = chain.then(function () {
          return toEmbeddable(im).then(function (e) {
            return (e.kind === 'jpg' ? out.embedJpg(e.buf) : out.embedPng(e.buf));
          }).then(function (emb) {
            var pw, ph;
            if (fit === 'image') {
              /* 画像の実寸（96dpi想定）をページサイズにする */
              pw = emb.width * 72 / 96; ph = emb.height * 72 / 96;
            } else {
              var P = PAPER[paper] || PAPER.a4;
              var land = orient === 'landscape' ||
                (orient === 'auto' && emb.width > emb.height);
              pw = land ? P[1] : P[0];
              ph = land ? P[0] : P[1];
            }
            var page = out.addPage([pw, ph]);
            var availW = Math.max(1, pw - mpt * 2), availH = Math.max(1, ph - mpt * 2);
            if (fit === 'image') { availW = pw; availH = ph; }
            var s = Math.min(availW / emb.width, availH / emb.height);
            var dw = emb.width * s, dh = emb.height * s;
            page.drawImage(emb, { x: (pw - dw) / 2, y: (ph - dh) / 2, width: dw, height: dh });
            FT.prog('prog', (i + 1) / (imgs.length + 1));
            return FT.yield();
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
      FT.download(blob, FT.stem(imgs[0].name) + (imgs.length > 1 ? '_ほか' + (imgs.length - 1) + '枚' : '') + '.pdf');
      FT.msg('msg', 'ok', '<b>PDFにしました。</b>' + imgs.length + 'ページ・' + FT.bytes(blob.size) +
        'をダウンロードしました。画像はこの端末の中だけで処理され、サーバーには送信していません。');
    }).catch(function (e) {
      FT.msg('msg', 'err', 'PDFにできませんでした：' + FT.explain(e));
    }).then(function () {
      busy = false; sync();
      setTimeout(function () { FT.prog('prog', null); }, 900);
    });
  });

  sync();
})();
