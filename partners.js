/* 提携サービス枠（アフィリエイト）。書類を作り終えた人の「次の一歩」を案内する。
 *
 * 使い方: ページ末尾に <script src="/partners.js" data-group="job" defer></script>
 *   data-group = job（履歴書・職務経歴書・志望動機）/ shinsotsu（エントリーシート）/ engineer（スキルシート）/ taishoku（退職届）
 *   engineer が空のときは job の内容を出す。shinsotsu（新卒）は job を出さない
 *   （job の第二新卒エージェントneo は「新卒での就職希望者」を否認条件にしているため）。
 *
 * 方針（2026-12-14 決定）: 収益の柱は PRO。提携枠は PRO の対象にならない人（求職者・退職する人）向けのページだけに置く。
 *   請求書・見積書・領収書などの業務用ページには置かない（会計ソフト等は PRO と競合するため）。biz グループは廃止。
 *
 * 安全設計:
 *  - 下の PARTNERS の該当グループが空なら何も表示しない（このファイルを入れただけでは画面は変わらない）。
 *  - url は ASP（A8.net・もしもアフィリエイト等）で発行された広告リンクを、そのまま貼る。
 *  - 表示には必ず「PR」表記を付ける（景品表示法のステルスマーケティング規制への対応）。
 *  - 外部の計測スクリプトは読み込まない。リンクは rel="sponsored noopener" で新しいタブに開く。
 *
 * 1件の書式: { name:'サービス名', lead:'一言（30字前後）', url:'https://…', pixel:'https://…', cta:'無料で登録する' }
 *   url   … A8の「広告リンク」テキストリンクの href（https://px.a8.net/svt/ejp?a8mat=…）
 *   pixel … 同じコードの 1×1 画像の src（https://www●●.a8.net/0.gif?a8mat=…）。表示回数の計測用。任意
 *   url が空のエントリは表示しない（広告リンク未取得のあいだは何も出ない）。
 */
(function () {
  var PARTNERS = {
    // 転職（履歴書・職務経歴書・志望動機）
    job: [
      // 2026-12-15 A8で提携承認（ネオキャリア）。対象は19〜29歳。新卒希望・30歳以上は否認。
      // 訴求NG: ブラック等の表現、高収入をうたう表現、フルリモート等の勤務形態。
      { name: '第二新卒エージェントneo', lead: '20代の第二新卒・既卒・フリーター向けの無料転職サポート', url: 'https://px.a8.net/svt/ejp?a8mat=4BIRAC+4A7B8A+3Y6M+631SY', pixel: 'https://www16.a8.net/0.gif?a8mat=4BIRAC+4A7B8A+3Y6M+631SY', cta: '無料で相談する' }
    ],
    // 新卒・就活（エントリーシート）。空なら job を表示
    shinsotsu: [],
    // ITエンジニア（スキルシート）。空なら job を表示
    engineer: [
      // 2026-12-17 A8で提携承認（明光キャリアパートナーズ エンジニア転職）。対象はITエンジニア経験者。東京・大阪以外は否認。
      // サービス名は A8 素材の表記「strategy career」。成果条件: 新規・エンジニア経験者。否認: 東京・大阪以外の就職希望。
      // 広告リンク: A8 素材ID 002（テキスト）、掲載サイト 002 Free BizDoc。
      { name: 'strategy career（明光キャリアパートナーズ）', lead: '東京・大阪で転職したいエンジニア経験者向けの転職支援', url: 'https://px.a8.net/svt/ejp?a8mat=4BIRAC+4BZM1M+5P1E+5YRHE', pixel: 'https://www15.a8.net/0.gif?a8mat=4BIRAC+4BZM1M+5P1E+5YRHE', cta: '詳しく見る' }
    ],
    // 退職（退職届・退職願）
    taishoku: []
  };
  var FALLBACK = { engineer: 'job' };

  var TITLES = {
    job: '書類ができたら、次は応募先さがし',
    shinsotsu: 'エントリーシートができたら、次は企業さがし',
    engineer: 'スキルシートができたら、次は案件・求人さがし',
    taishoku: '退職の手続きに不安があるときは'
  };

  var me = document.currentScript || document.querySelector('script[src*="partners.js"]');
  var group = (me && me.getAttribute('data-group')) || '';
  // リンク未取得（url空）のエントリを除いてから判定する。engineer が実質空なら job を出す。
  function usable(g) { return (PARTNERS[g] || []).filter(function (p) { return safeUrl(p.url); }); }
  var list = usable(group);
  if (!list.length && FALLBACK[group]) list = usable(FALLBACK[group]);
  if (!list.length) return;

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function safeUrl(u) { return /^https:\/\//.test(u || '') ? u : ''; }
  function safePixel(u) { return /^https:\/\/[a-z0-9]+\.a8\.net\//.test(u || '') ? u : ''; }

  var items = list.map(function (p) {
    var u = safeUrl(p.url); var px = safePixel(p.pixel);
    return '<li class="pt-item"><div class="pt-txt"><b>' + esc(p.name) + '</b><span>' + esc(p.lead) + '</span></div>'
      + '<a class="pt-cta" href="' + esc(u) + '" target="_blank" rel="sponsored noopener">' + esc(p.cta || '詳しく見る') + ' →</a>'
      + (px ? '<img src="' + esc(px) + '" width="1" height="1" alt="" style="position:absolute;width:1px;height:1px;border:0">' : '')
      + '</li>';
  }).join('');
  if (!items) return;

  var css = '.pt-box{max-width:960px;margin:28px auto;padding:20px 22px;border:1px solid #d6e4fb;border-radius:16px;background:#f6f9ff}'
    + '.pt-head{display:flex;align-items:center;gap:10px;margin:0 0 12px}'
    + '.pt-head h2{margin:0;font-size:18px;line-height:1.5}'
    + '.pt-pr{flex:none;font-size:11px;font-weight:700;color:#5b6b85;border:1px solid #b9c6dc;border-radius:4px;padding:1px 6px}'
    + '.pt-list{list-style:none;margin:0;padding:0;display:grid;gap:10px}'
    + '.pt-item{display:flex;align-items:center;justify-content:space-between;gap:14px;background:#fff;border-radius:12px;padding:12px 14px;border:1px solid #e3ebf8}'
    + '.pt-txt b{display:block;font-size:15px}.pt-txt span{font-size:13px;color:#5b6b85}'
    + '.pt-cta{flex:none;background:#1256cf;color:#fff;font-weight:700;font-size:14px;text-decoration:none;border-radius:10px;padding:9px 14px}'
    + '.pt-note{margin:10px 2px 0;font-size:11px;color:#7a879c}'
    + '@media (max-width:600px){.pt-item{flex-direction:column;align-items:stretch}.pt-cta{text-align:center}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var box = document.createElement('section');
  box.className = 'pt-box';
  box.setAttribute('aria-label', '提携サービスのご案内（広告）');
  box.innerHTML = '<div class="pt-head"><span class="pt-pr">PR</span><h2>' + esc(TITLES[group] || 'おすすめのサービス') + '</h2></div>'
    + '<ul class="pt-list">' + items + '</ul>'
    + '<p class="pt-note">この枠は広告（アフィリエイト）です。リンク先でのお申し込みにより、当サイトが紹介料を受け取ることがあります。入力した書類の内容が提携先に送られることはありません。</p>';

  var anchor = document.querySelector('.faqwrap') || document.querySelector('footer');
  if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(box, anchor);
  else document.body.appendChild(box);
})();
