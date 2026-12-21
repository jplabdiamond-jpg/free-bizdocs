'use strict';
// インボイス登録番号(T＋13桁)の形式チェッカー。国税庁の検査用数字アルゴリズムに準拠。
(function () {
  var $ = function (id) { return document.getElementById(id); };
  var numEl = $('num'), verdict = $('verdict'), brk = $('brk'),
      rInput = $('r-input'), rLen = $('r-len'), rCd = $('r-cd'),
      checkBtn = $('checkbtn'), lookupBtn = $('lookupbtn'), lookupNote = $('lookupnote'),
      lookupOut = $('lookup-out');

  // 全角数字→半角、T/ハイフン/空白などを除去して数字だけにする
  function normalize(raw) {
    if (!raw) return '';
    var s = String(raw).replace(/[０-９]/g, function (c) { return String.fromCharCode(c.charCodeAt(0) - 0xFEE0); });
    s = s.replace(/[^0-9]/g, ''); // T・ハイフン・スペース・全角T等を全部除去
    return s;
  }

  // 国税庁の検査用数字: 9 − ( Σ(基礎番号の各桁 × 重み) mod 9 )
  // 重みは下の桁から数えて奇数番目=1, 偶数番目=2。先頭1桁が検査用数字、続く12桁が基礎番号。
  function computeCheckDigit(base12) {
    var sum = 0;
    // base12[0]が最上位、base12[11]が最下位。下から数えた位置 p = 12 - i。
    for (var i = 0; i < 12; i++) {
      var pn = base12.charCodeAt(i) - 48;
      var posFromRight = 12 - i;      // 1..12
      var weight = (posFromRight % 2 === 1) ? 1 : 2; // 奇数番目=1, 偶数番目=2
      sum += pn * weight;
    }
    return 9 - (sum % 9);
  }

  function setVerdict(state, title) {
    verdict.textContent = title;
    verdict.style.color = state === 'ok' ? '#15803d' : (state === 'ng' ? '#b91c1c' : '');
  }

  function doCheck() {
    lookupOut.hidden = true; lookupOut.innerHTML = '';
    var digits = normalize(numEl.value);
    brk.hidden = false;
    rInput.textContent = digits ? ('T' + digits) : '—';
    rLen.textContent = digits.length + ' 桁';
    if (digits.length === 0) {
      setVerdict('', '番号を入力してください');
      rCd.textContent = '—'; lookupBtn.hidden = true; lookupNote.hidden = true; return;
    }
    if (digits.length !== 13) {
      setVerdict('ng', digits.length < 13 ? '桁が足りません（13桁必要）' : '桁が多すぎます（13桁必要）');
      rCd.textContent = '—'; lookupBtn.hidden = true; lookupNote.hidden = true; return;
    }
    var given = digits.charCodeAt(0) - 48;
    var expect = computeCheckDigit(digits.slice(1));
    rCd.textContent = '入力 ' + given + ' / 期待値 ' + expect;
    if (given === expect) {
      setVerdict('ok', '✓ 形式は正しい番号です');
      lookupBtn.hidden = false; lookupNote.hidden = false;
      lookupBtn.dataset.num = digits;
    } else {
      setVerdict('ng', '✕ 検査用数字が一致しません（入力ミスの可能性）');
      lookupBtn.hidden = true; lookupNote.hidden = true;
    }
  }

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]; }); }

  // 任意: 国税庁API照会（アプリケーションID設定後に有効化。未設定なら準備中表示）
  function doLookup() {
    var digits = lookupBtn.dataset.num;
    if (!digits || digits.length !== 13) return;
    lookupOut.hidden = false;
    lookupOut.innerHTML = '<div class="r"><span class="k">国税庁照会</span><span class="v">照会中…</span></div>';
    lookupBtn.disabled = true;
    fetch('/api/invoice-lookup?n=' + encodeURIComponent(digits), { headers: { 'accept': 'application/json' } })
      .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, status: r.status, j: j }; }); })
      .then(function (res) {
        if (res.status === 501 || (res.j && res.j.pending)) {
          lookupOut.innerHTML = '<div class="note" style="margin:0">実在確認（登録名の表示）は準備中です。現時点では、形式チェックの結果と、' +
            '<a href="https://www.invoice-kohyo.nta.go.jp/" target="_blank" rel="noopener">国税庁の公表サイト</a>での確認をご利用ください。</div>';
          return;
        }
        if (!res.ok || !res.j || res.j.error) {
          lookupOut.innerHTML = '<div class="note" style="margin:0">照会できませんでした。時間をおいて再度お試しいただくか、' +
            '<a href="https://www.invoice-kohyo.nta.go.jp/" target="_blank" rel="noopener">国税庁の公表サイト</a>でご確認ください。</div>';
          return;
        }
        var d = res.j;
        if (d.registered === false) {
          lookupOut.innerHTML = '<div class="r m"><span class="k">国税庁照会</span><span class="v" style="color:#b91c1c">登録が見つかりません</span></div>' +
            '<div class="note" style="margin:6px 0 0">この番号は、現在公表されている適格請求書発行事業者として見つかりませんでした。失効・取消や入力誤りの可能性があります。</div>';
          return;
        }
        var rows = '';
        if (d.name) rows += '<div class="r"><span class="k">氏名・名称</span><span class="v">' + esc(d.name) + '</span></div>';
        if (d.registeredDate) rows += '<div class="r"><span class="k">登録年月日</span><span class="v">' + esc(d.registeredDate) + '</span></div>';
        if (d.address) rows += '<div class="r"><span class="k">所在地</span><span class="v">' + esc(d.address) + '</span></div>';
        if (d.disposalDate || d.expireDate) rows += '<div class="r m"><span class="k">失効・取消</span><span class="v" style="color:#b91c1c">' + esc(d.disposalDate || d.expireDate) + '</span></div>';
        var st = d.status || '有効';
        var stHtml = st === '有効' ? '<span class="v" style="color:#15803d">登録あり（有効）</span>' : '<span class="v" style="color:#b91c1c">' + esc(st) + '</span>';
        lookupOut.innerHTML = '<div class="r m"><span class="k">国税庁照会</span>' + stHtml + '</div>' + rows +
          '<div class="note" style="margin:6px 0 0">最新・正確な内容は<a href="https://www.invoice-kohyo.nta.go.jp/" target="_blank" rel="noopener">国税庁の公表サイト</a>でご確認ください。</div>';
      })
      .catch(function () {
        lookupOut.innerHTML = '<div class="note" style="margin:0">通信エラーが発生しました。' +
          '<a href="https://www.invoice-kohyo.nta.go.jp/" target="_blank" rel="noopener">国税庁の公表サイト</a>でご確認ください。</div>';
      })
      .then(function () { lookupBtn.disabled = false; });
  }


  // ---- 一括チェック（形式＋国税庁照会）----
  var bulkEl = $('bulknum'), bulkBtn = $('bulkbtn'), csvBtn = $('csvbtn'),
      bulkSum = $('bulk-sum'), bulkOut = $('bulk-out');
  var lastRows = [];

  function splitInput(t) {
    return String(t || '').split(/[\r\n,、\s]+/).map(function (x) { return x.trim(); }).filter(Boolean).slice(0, 100);
  }
  // APIが使えないときのローカル形式判定
  function localRow(raw) {
    var d = normalize(raw);
    if (d.length !== 13) return { number: raw, status: '形式エラー', name: '', kind: '', registrationDate: '', note: d.length + '桁（13桁必要）' };
    var ok = (d.charCodeAt(0) - 48) === computeCheckDigit(d.slice(1));
    return { number: 'T' + d, status: ok ? '形式OK' : '検査用数字エラー', name: '', kind: '', registrationDate: '', note: ok ? '' : '入力ミスの可能性' };
  }
  function cls(st) {
    if (st === '有効' || st === '形式OK') return '#15803d';
    if (st === '取消' || st === '失効' || st === '該当なし') return '#b91c1c';
    return '#a16207';
  }
  function renderRows(rows, mode) {
    lastRows = rows;
    if (!rows.length) { bulkOut.innerHTML = ''; return; }
    var head = mode === 'full'
      ? '<tr><th>登録番号</th><th>状態</th><th>氏名・名称</th><th>区分</th><th>登録年月日</th></tr>'
      : '<tr><th>登録番号</th><th>形式</th><th>備考</th></tr>';
    var body = rows.map(function (r) {
      var c = '<td style="color:' + cls(r.status) + ';font-weight:700;white-space:nowrap">' + esc(r.status) + '</td>';
      return mode === 'full'
        ? '<tr><td style="white-space:nowrap">' + esc(r.number) + '</td>' + c + '<td>' + esc(r.name || '') + '</td><td style="white-space:nowrap">' + esc(r.kind || '') + '</td><td style="white-space:nowrap">' + esc(r.registrationDate || '') + '</td></tr>'
        : '<tr><td style="white-space:nowrap">' + esc(r.number) + '</td>' + c + '<td>' + esc(r.note || '') + '</td></tr>';
    }).join('');
    bulkOut.innerHTML = '<table style="width:100%;border-collapse:collapse;font-size:13.5px">'
      + '<thead style="position:sticky;top:0;background:#f4f8ff"><tr>' + head.replace(/<tr>|<\/tr>/g, '') + '</tr></thead>'
      + '<tbody>' + body + '</tbody></table>';
    bulkOut.querySelectorAll('th,td').forEach(function (el) {
      el.style.border = '1px solid #e6ecf3'; el.style.padding = '7px 9px'; el.style.textAlign = 'left'; el.style.verticalAlign = 'top';
    });
    csvBtn.hidden = false;
  }
  function summarize(rows) {
    var n = {};
    rows.forEach(function (r) { n[r.status] = (n[r.status] || 0) + 1; });
    return Object.keys(n).map(function (k) { return k + ' ' + n[k] + '件'; }).join(' / ');
  }
  function doBulk() {
    var items = splitInput(bulkEl.value);
    if (!items.length) { bulkSum.textContent = '番号を貼り付けてください'; bulkOut.innerHTML = ''; csvBtn.hidden = true; return; }
    bulkSum.textContent = '照会中…（' + items.length + '件）';
    bulkOut.innerHTML = ''; csvBtn.hidden = true; bulkBtn.disabled = true;
    fetch('/api/invoice-lookup', {
      method: 'POST', headers: { 'content-type': 'application/json' }, body: JSON.stringify({ text: items.join('\n') })
    }).then(function (r) { return r.json().then(function (j) { return { status: r.status, j: j }; }); })
      .then(function (res) {
        if (res.status === 501 || (res.j && res.j.pending)) {
          var rows = items.map(localRow);
          bulkSum.textContent = summarize(rows);
          renderRows(rows, 'local');
          $('bulk-note').innerHTML = '国税庁への実在照会は準備中のため、<strong>形式チェックの結果</strong>を表示しています。事業者名や有効・失効は<a href="https://www.invoice-kohyo.nta.go.jp/" target="_blank" rel="noopener">国税庁の公表サイト</a>でご確認ください。';
          return;
        }
        if (!res.j || res.j.error || !res.j.rows) { bulkSum.textContent = '照会できませんでした'; return; }
        bulkSum.textContent = summarize(res.j.rows);
        renderRows(res.j.rows, 'full');
      })
      .catch(function () { bulkSum.textContent = '通信エラーが発生しました'; })
      .then(function () { bulkBtn.disabled = false; });
  }
  function doCsv() {
    if (!lastRows.length) return;
    var cols = ['number', 'status', 'name', 'kind', 'registrationDate', 'disposalDate', 'expireDate', 'address'];
    var head = ['登録番号', '状態', '氏名・名称', '区分', '登録年月日', '取消年月日', '失効年月日', '所在地'];
    var q = function (v) { return '"' + String(v == null ? '' : v).replace(/"/g, '""') + '"'; };
    var csv = head.map(q).join(',') + '\r\n'
      + lastRows.map(function (r) { return cols.map(function (c) { return q(r[c]); }).join(','); }).join('\r\n');
    var blob = new Blob(['﻿' + csv], { type: 'text/csv;charset=utf-8' }); // BOM付きでExcelの文字化けを防ぐ
    var a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = 'invoice-number-check.csv';
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
  }
  if (bulkBtn) bulkBtn.addEventListener('click', doBulk);
  if (csvBtn) csvBtn.addEventListener('click', doCsv);

  checkBtn.addEventListener('click', doCheck);
  numEl.addEventListener('keydown', function (e) { if (e.key === 'Enter') doCheck(); });
  lookupBtn.addEventListener('click', doLookup);
})();
