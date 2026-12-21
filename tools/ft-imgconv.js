/* 画像の形式変換・リサイズ・圧縮。JPG/PNG/WebP。複数枚はZIPでまとめて保存。ブラウザ内完結。 */
(function () {
  'use strict';
  var imgs = [], busy = false;

  var listEl = FT.$('flist'), barEl = FT.$('ftbar'), emptyEl = FT.$('empty'),
    optEl = FT.$('opts'), runEl = FT.$('run');

  /* WebP で書き出せるかを実際に試して判定する */
  var canWebp = (function () {
    try {
      var c = document.createElement('canvas'); c.width = c.height = 1;
      return c.toDataURL('image/webp').indexOf('data:image/webp') === 0;
    } catch (e) { return false; }
  })();

  function sync() {
    var has = imgs.length > 0;
    emptyEl.style.display = has ? 'none' : '';
    [barEl, listEl, optEl].forEach(function (e) { e.style.display = has ? '' : 'none'; });
    runEl.disabled = busy || !has;
    var tot = imgs.reduce(function (a, i) { return a + i.size; }, 0);
    FT.$('cnt').innerHTML = '<b>' + imgs.length + '</b> 枚・合計 <b>' + FT.bytes(tot) + '</b>';
    FT.$('runlabel').textContent = has
      ? (imgs.length === 1 ? '変換してダウンロード' : imgs.length + '枚を変換（ZIP）')
      : '画像を追加してください';
    var fmt = FT.$('fmt').value;
    FT.$('qrow').style.display = fmt === 'png' ? 'none' : '';
    FT.$('bgrow').style.display = (fmt === 'jpeg') ? '' : 'none';
    FT.$('wrow').style.display = FT.$('resize').value === 'none' ? 'none' : '';
  }

  function render() {
    listEl.innerHTML = '';
    imgs.forEach(function (im, i) {
      var it = FT.el('div', 'fitem');
      it.setAttribute('data-idx', i);
      it.innerHTML =
        '<img class="th" alt="" src="' + im.url + '" style="height:38px;object-fit:cover">' +
        '<div class="meta"><div class="nm"></div>' +
        '<div class="sub">' + im.w + '×' + im.h + 'px・' + FT.bytes(im.size) + '</div></div>' +
        '<div class="ops"><button class="iconbtn del" data-a="rm" title="削除">' + FT.icon('del') + '</button></div>';
      it.querySelector('.nm').textContent = im.name;
      listEl.appendChild(it);
    });
    sync();
  }

  listEl.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-a]'); if (!b) return;
    var i = parseInt(b.closest('.fitem').getAttribute('data-idx'), 10);
    URL.revokeObjectURL(imgs[i].url); imgs.splice(i, 1); render();
  });

  function add(list) {
    FT.msg('msg');
    var jobs = [].slice.call(list).map(function (file) {
      var url = URL.createObjectURL(file);
      return FT.loadImage(url).then(function (im) {
        return { file: file, name: file.name, size: file.size, url: url, w: im.naturalWidth, h: im.naturalHeight };
      }).catch(function () { URL.revokeObjectURL(url); return { error: file.name }; });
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
        '<br>iPhoneのHEIC写真はブラウザが対応していないため扱えません。iPhoneの「設定 → カメラ → フォーマット → 互換性優先」でJPEG保存にしてください。');
    }
  });

  FT.$('clear').addEventListener('click', function () {
    imgs.forEach(function (i) { URL.revokeObjectURL(i.url); });
    imgs = []; FT.msg('msg'); FT.$('results').innerHTML = ''; render();
  });
  FT.$('fmt').addEventListener('change', sync);
  FT.$('resize').addEventListener('change', sync);
  FT.$('q').addEventListener('input', function () { FT.$('qval').textContent = this.value + '%'; });

  if (!canWebp) {
    var o = FT.$('fmt').querySelector('option[value=webp]');
    if (o) { o.disabled = true; o.textContent = 'WebP（このブラウザでは非対応）'; }
  }

  function targetSize(im, mode, val) {
    if (mode === 'none') return { w: im.w, h: im.h };
    var s;
    if (mode === 'long') s = val / Math.max(im.w, im.h);
    else if (mode === 'width') s = val / im.w;
    else if (mode === 'pct') s = val / 100;
    else s = 1;
    if (mode !== 'pct' && s > 1) s = 1;   /* 拡大はしない（画質が落ちるだけ） */
    return { w: Math.max(1, Math.round(im.w * s)), h: Math.max(1, Math.round(im.h * s)) };
  }

  runEl.addEventListener('click', function () {
    if (busy || !imgs.length) return;
    busy = true; sync(); FT.msg('msg'); FT.prog('prog', 0);
    FT.$('results').innerHTML = '';

    var fmt = FT.$('fmt').value;
    var mime = fmt === 'png' ? 'image/png' : (fmt === 'webp' ? 'image/webp' : 'image/jpeg');
    var ext = fmt === 'jpeg' ? 'jpg' : fmt;
    var q = (parseInt(FT.$('q').value, 10) || 85) / 100;
    var mode = FT.$('resize').value;
    var val = parseInt(FT.$('rval').value, 10) || 1600;
    var bg = FT.$('bg').value;

    var zip = imgs.length > 1 ? new JSZip() : null;
    var outs = [], chain = Promise.resolve();

    imgs.forEach(function (im, i) {
      chain = chain.then(function () {
        return FT.loadImage(im.url).then(function (el) {
          var t = targetSize(im, mode, val);
          var cv = document.createElement('canvas');
          cv.width = t.w; cv.height = t.h;
          var cx = cv.getContext('2d', { alpha: fmt !== 'jpeg' });
          cx.imageSmoothingQuality = 'high';
          if (fmt === 'jpeg') { cx.fillStyle = bg; cx.fillRect(0, 0, t.w, t.h); }
          cx.drawImage(el, 0, 0, t.w, t.h);
          return FT.canvasToBlob(cv, mime, fmt === 'png' ? undefined : q).then(function (blob) {
            cv.width = cv.height = 0;
            var nm = FT.stem(im.name) + '.' + ext;
            if (zip) zip.file(FT.safeName(nm), blob);
            outs.push({ name: nm, blob: blob, before: im.size, w: t.w, h: t.h });
            FT.prog('prog', (i + 1) / (imgs.length + (zip ? 1 : 0)));
            return FT.yield();
          });
        });
      });
    });

    chain.then(function () {
      /* 1枚ずつでも個別にダウンロードできるよう結果を並べる */
      var box = FT.$('results');
      outs.forEach(function (o) {
        var cut = o.before > 0 ? Math.round((1 - o.blob.size / o.before) * 100) : 0;
        var it = FT.el('div', 'ritem');
        it.innerHTML = '<div class="meta"><div class="nm"></div><div class="sub">' +
          o.w + '×' + o.h + 'px・' + FT.bytes(o.before) + ' → ' + FT.bytes(o.blob.size) +
          (cut > 0 ? ' <span class="cut">' + cut + '%削減</span>' : '') +
          '</div></div><a class="dl" href="#">保存</a>';
        it.querySelector('.nm').textContent = o.name;
        it.querySelector('a.dl').addEventListener('click', function (e) {
          e.preventDefault(); FT.download(o.blob, o.name);
        });
        box.appendChild(it);
      });

      if (!zip) { FT.download(outs[0].blob, outs[0].name); return; }
      return zip.generateAsync({ type: 'blob', compression: 'STORE' }).then(function (b) {
        FT.download(b, '画像' + outs.length + '枚_' + ext + '.zip');
      });
    }).then(function () {
      FT.prog('prog', 1);
      var before = imgs.reduce(function (a, i) { return a + i.size; }, 0);
      var after = outs.reduce(function (a, o) { return a + o.blob.size; }, 0);
      var cut = before > 0 ? Math.round((1 - after / before) * 100) : 0;
      FT.msg('msg', 'ok', '<b>変換しました。</b>' + outs.length + '枚・' +
        FT.bytes(before) + ' → ' + FT.bytes(after) +
        (cut > 0 ? '（' + cut + '%削減）' : '') +
        '。画像はこの端末の中だけで処理され、サーバーには送信していません。');
    }).catch(function (e) {
      FT.msg('msg', 'err', '変換できませんでした：' + FT.explain(e));
    }).then(function () {
      busy = false; sync();
      setTimeout(function () { FT.prog('prog', null); }, 900);
    });
  });

  sync();
})();
