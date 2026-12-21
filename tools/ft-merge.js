/* PDF結合。複数のPDFを並べ替えて1つにまとめる。すべてブラウザ内で処理。 */
(function () {
  'use strict';
  var files = [];   // {file, name, size, pages, buf, thumb}
  var busy = false;

  var listEl = FT.$('flist'), barEl = FT.$('ftbar'), runEl = FT.$('run'),
    cntEl = FT.$('cnt'), emptyEl = FT.$('empty');

  function total() { return files.reduce(function (a, f) { return a + (f.pages || 0); }, 0); }

  function sync() {
    var has = files.length > 0;
    emptyEl.style.display = has ? 'none' : '';
    barEl.style.display = has ? '' : 'none';
    listEl.style.display = has ? '' : 'none';
    runEl.disabled = files.length < 2 || busy;
    cntEl.innerHTML = '<b>' + files.length + '</b> ファイル / 合計 <b>' + total() + '</b> ページ';
    FT.$('runlabel').textContent = files.length < 2
      ? 'PDFを2つ以上追加してください'
      : files.length + '個のPDFを結合してダウンロード';
  }

  function render() {
    listEl.innerHTML = '';
    files.forEach(function (f, i) {
      var it = FT.el('div', 'fitem');
      it.setAttribute('draggable', 'true');
      it.setAttribute('data-idx', i);
      it.innerHTML =
        '<span class="grip" title="ドラッグで並べ替え">⣿</span>' +
        (f.thumb ? '' : '<span class="th"></span>') +
        '<div class="meta"><div class="nm"></div>' +
        '<div class="sub">' + (f.pages ? f.pages + 'ページ・' : '') + FT.bytes(f.size) + '</div></div>' +
        '<div class="ops">' +
        '<button class="iconbtn" data-a="up" title="上へ"' + (i === 0 ? ' disabled' : '') + '>' + FT.icon('up2') + '</button>' +
        '<button class="iconbtn" data-a="dn" title="下へ"' + (i === files.length - 1 ? ' disabled' : '') + '>' + FT.icon('dn2') + '</button>' +
        '<button class="iconbtn del" data-a="rm" title="削除">' + FT.icon('del') + '</button>' +
        '</div>';
      it.querySelector('.nm').textContent = f.name;
      if (f.thumb) it.insertBefore(f.thumb, it.children[1]);
      listEl.appendChild(it);
    });
    sync();
  }

  listEl.addEventListener('click', function (e) {
    var b = e.target.closest('button[data-a]'); if (!b) return;
    var i = parseInt(b.closest('.fitem').getAttribute('data-idx'), 10);
    var a = b.getAttribute('data-a');
    if (a === 'rm') files.splice(i, 1);
    else if (a === 'up' && i > 0) files.splice(i - 1, 0, files.splice(i, 1)[0]);
    else if (a === 'dn' && i < files.length - 1) files.splice(i + 1, 0, files.splice(i, 1)[0]);
    render();
  });

  FT.sortable(listEl, '.fitem', function (order) {
    files = order.map(function (i) { return files[i]; });
    render();
  });

  function add(list) {
    FT.msg('msg');
    var jobs = [].slice.call(list).map(function (file) {
      return FT.readBuf(file).then(function (buf) {
        return FT.openPdf(buf).then(function (doc) {
          return doc.getPage(1).then(function (pg) {
            return FT.renderPage(pg, 38).then(function (cv) {
              cv.className = 'th';
              return { file: file, name: file.name, size: file.size, pages: doc.numPages, buf: buf, thumb: cv };
            });
          });
        });
      }).catch(function (e) {
        return { error: file.name + '：' + FT.explain(e) };
      });
    });

    Promise.all(jobs).then(function (res) {
      var errs = [];
      res.forEach(function (r) { if (r.error) errs.push(r.error); else files.push(r); });
      if (errs.length) FT.msg('msg', 'err', '<b>読み込めなかったファイル</b><br>' + errs.join('<br>'));
      render();
    });
  }

  FT.dropzone('drop', {
    accept: ['pdf'], multiple: true, onFiles: add,
    onReject: function (names) {
      FT.msg('msg', 'err', 'PDF以外は結合できません：' + names.join('、') +
        '<br>画像をPDFにまとめたい場合は <a href="/tools/image-to-pdf" style="color:inherit;text-decoration:underline">画像→PDF変換</a> をお使いください。');
    }
  });

  FT.$('clear').addEventListener('click', function () { files = []; FT.msg('msg'); render(); });
  FT.$('byname').addEventListener('click', function () {
    files.sort(function (a, b) { return a.name.localeCompare(b.name, 'ja', { numeric: true }); });
    render();
  });

  runEl.addEventListener('click', function () {
    if (busy || files.length < 2) return;
    busy = true; sync(); FT.msg('msg'); FT.prog('prog', 0);

    var L = FT.pdflib();
    L.PDFDocument.create().then(function (out) {
      var chain = Promise.resolve();
      files.forEach(function (f, i) {
        chain = chain.then(function () {
          return FT.loadPdfLib(f.buf).then(function (src) {
            return out.copyPages(src, src.getPageIndices()).then(function (pgs) {
              pgs.forEach(function (p) { out.addPage(p); });
              FT.prog('prog', (i + 1) / (files.length + 1));
              return FT.yield();
            });
          });
        });
      });
      return chain.then(function () {
        out.setProducer('Free BizDoc');
        out.setCreator('Free BizDoc');
        return out.save();
      });
    }).then(function (bytes) {
      FT.prog('prog', 1);
      var blob = new Blob([bytes], { type: 'application/pdf' });
      var name = FT.stem(files[0].name) + '_ほか' + (files.length - 1) + '件_結合.pdf';
      FT.download(blob, name);
      FT.msg('msg', 'ok', '<b>結合しました。</b>' + total() + 'ページ・' + FT.bytes(blob.size) +
        'のPDFをダウンロードしました。ファイルはこの端末の中だけで処理され、サーバーには送信していません。');
    }).catch(function (e) {
      FT.msg('msg', 'err', '結合できませんでした：' + FT.explain(e));
    }).then(function () {
      busy = false; sync();
      setTimeout(function () { FT.prog('prog', null); }, 900);
    });
  });

  sync();
})();
