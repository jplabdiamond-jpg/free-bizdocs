/* CSV ⇄ Excel(xlsx) 変換。文字コード自動判定（UTF-8 / Shift_JIS）と
   Excelで開いたときに文字化けしない BOM 付きUTF-8出力に対応。ブラウザ内完結。 */
(function () {
  'use strict';
  var wb = null, srcName = '', sheetIdx = 0, busy = false;

  var emptyEl = FT.$('empty'), barEl = FT.$('ftbar'), optEl = FT.$('opts'),
    tabsEl = FT.$('tabs'), prevEl = FT.$('tprev'), runEl = FT.$('run');

  /* ---- 文字コード判定: UTF-8 として破綻しなければ UTF-8、だめなら Shift_JIS ---- */
  function decodeText(buf) {
    var u8 = new Uint8Array(buf);
    if (u8.length >= 3 && u8[0] === 0xEF && u8[1] === 0xBB && u8[2] === 0xBF) {
      return { text: new TextDecoder('utf-8').decode(u8.subarray(3)), enc: 'UTF-8 (BOM付き)' };
    }
    try {
      var t = new TextDecoder('utf-8', { fatal: true }).decode(u8);
      return { text: t, enc: 'UTF-8' };
    } catch (e) { }
    try {
      return { text: new TextDecoder('shift_jis').decode(u8), enc: 'Shift_JIS' };
    } catch (e2) {
      return { text: new TextDecoder('utf-8').decode(u8), enc: 'UTF-8（推定）' };
    }
  }

  function sync() {
    var has = !!wb;
    emptyEl.style.display = has ? 'none' : '';
    [barEl, optEl, tabsEl, prevEl].forEach(function (e) { e.style.display = has ? '' : 'none'; });
    if (!has) return;
    tabsEl.style.display = wb.SheetNames.length > 1 ? '' : 'none';
    runEl.disabled = busy;
    var to = FT.$('to').value;
    FT.$('runlabel').textContent =
      to === 'xlsx' ? 'Excel（.xlsx）で保存' :
        to === 'csv' ? 'CSVで保存' : 'タブ区切り（.txt）で保存';
    FT.$('encrow').style.display = to === 'xlsx' ? 'none' : '';
    FT.$('allrow').style.display = (to !== 'xlsx' && wb.SheetNames.length > 1) ? '' : 'none';
  }

  function renderTabs() {
    tabsEl.innerHTML = '';
    wb.SheetNames.forEach(function (n, i) {
      var b = FT.el('button', null, '');
      b.textContent = n;
      b.setAttribute('aria-pressed', i === sheetIdx ? 'true' : 'false');
      b.addEventListener('click', function () { sheetIdx = i; renderTabs(); renderPreview(); });
      tabsEl.appendChild(b);
    });
  }

  function renderPreview() {
    var ws = wb.Sheets[wb.SheetNames[sheetIdx]];
    var rows = XLSX.utils.sheet_to_json(ws, { header: 1, blankrows: false, defval: '' });
    var maxR = 200, maxC = 40;
    var cols = 0;
    rows.slice(0, maxR).forEach(function (r) { cols = Math.max(cols, r.length); });
    cols = Math.min(cols, maxC);

    var h = '<table><thead><tr><th class="rn"></th>';
    for (var c = 0; c < cols; c++) h += '<th>' + XLSX.utils.encode_col(c) + '</th>';
    h += '</tr></thead><tbody>';
    rows.slice(0, maxR).forEach(function (r, ri) {
      h += '<tr><td class="rn">' + (ri + 1) + '</td>';
      for (var c = 0; c < cols; c++) {
        var v = r[c] == null ? '' : String(r[c]);
        if (v.length > 60) v = v.slice(0, 60) + '…';
        h += '<td>' + v.replace(/[&<>]/g, function (m) {
          return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[m];
        }) + '</td>';
      }
      h += '</tr>';
    });
    h += '</tbody></table>';
    prevEl.innerHTML = h;

    var more = [];
    if (rows.length > maxR) more.push((rows.length - maxR) + '行');
    FT.$('cnt').innerHTML = '<b>' + rows.length + '</b> 行 × <b>' + cols + '</b> 列' +
      (more.length ? '（画面には先頭' + maxR + '行のみ表示。保存時は全件）' : '');
  }

  function load(list) {
    var file = list[0];
    FT.msg('msg'); FT.prog('prog', .3);
    var isCsv = /\.(csv|txt|tsv)$/i.test(file.name);

    FT.readBuf(file).then(function (buf) {
      if (isCsv) {
        var d = decodeText(buf);
        wb = XLSX.read(d.text, { type: 'string', raw: false });
        FT.msg('msg', 'info', '文字コードを <b>' + d.enc + '</b> として読み込みました。' +
          '表示が文字化けしている場合は、元ファイルの文字コードをご確認ください。');
      } else {
        wb = XLSX.read(new Uint8Array(buf), { type: 'array', cellDates: true });
        /* 入力がExcelなら出力は既定でCSVにしておく */
        FT.$('to').value = 'csv';
      }
      srcName = file.name; sheetIdx = 0;
      renderTabs(); renderPreview(); sync();
      FT.prog('prog', null);
    }).catch(function (e) {
      FT.prog('prog', null);
      FT.msg('msg', 'err', 'ファイルを読み取れませんでした：' + FT.explain(e));
    });
  }

  FT.dropzone('drop', {
    accept: ['csv', 'tsv', 'txt', 'xlsx', 'xls', 'xlsm', 'ods'], multiple: false, onFiles: load,
    onReject: function (n) {
      FT.msg('msg', 'err', 'この形式には対応していません：' + n.join('、') +
        '<br>CSV・TSV・Excel（.xlsx / .xls / .xlsm）・ODS に対応しています。');
    }
  });

  FT.$('to').addEventListener('change', sync);

  runEl.addEventListener('click', function () {
    if (busy || !wb) return;
    busy = true; sync(); FT.msg('msg');

    try {
      var to = FT.$('to').value;
      var stem = FT.stem(srcName);

      if (to === 'xlsx') {
        var out = XLSX.write(wb, { bookType: 'xlsx', type: 'array' });
        var blob = new Blob([out], { type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' });
        FT.download(blob, stem + '.xlsx');
        FT.msg('msg', 'ok', '<b>Excelファイルを保存しました。</b>' + FT.bytes(blob.size) +
          '（シート' + wb.SheetNames.length + '件）。ファイルはこの端末の中だけで処理されています。');
      } else {
        var sep = to === 'tsv' ? '\t' : ',';
        var ext = to === 'tsv' ? 'txt' : 'csv';
        var bom = FT.$('enc').value === 'bom';
        var all = FT.$('allsheets').checked && wb.SheetNames.length > 1;
        var names = all ? wb.SheetNames : [wb.SheetNames[sheetIdx]];

        if (names.length === 1) {
          var txt = XLSX.utils.sheet_to_csv(wb.Sheets[names[0]], { FS: sep, blankrows: false });
          var b = new Blob([(bom ? '\uFEFF' : '') + txt], { type: 'text/' + (to === 'tsv' ? 'plain' : 'csv') + ';charset=utf-8' });
          FT.download(b, stem + (all ? '' : (wb.SheetNames.length > 1 ? '_' + names[0] : '')) + '.' + ext);
          FT.msg('msg', 'ok', '<b>保存しました。</b>' + FT.bytes(b.size) +
            (bom ? '（BOM付きUTF-8。Excelでそのまま開いても文字化けしません）' : '（BOMなしUTF-8）') + '。');
        } else {
          var zip = new JSZip();
          names.forEach(function (n) {
            var t = XLSX.utils.sheet_to_csv(wb.Sheets[n], { FS: sep, blankrows: false });
            zip.file(FT.safeName(stem + '_' + n + '.' + ext), (bom ? '\uFEFF' : '') + t);
          });
          zip.generateAsync({ type: 'blob' }).then(function (zb) {
            FT.download(zb, stem + '_' + names.length + 'シート.zip');
            FT.msg('msg', 'ok', '<b>' + names.length + 'シートを' + ext.toUpperCase() +
              'で保存しました。</b>ZIP（' + FT.bytes(zb.size) + '）をダウンロードしました。');
          });
        }
      }
    } catch (e) {
      FT.msg('msg', 'err', '変換できませんでした：' + FT.explain(e));
    }
    busy = false; sync();
  });

  sync();
})();
