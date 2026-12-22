#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Free BizDoc ファイルツール（PDF・画像・表）のページ生成。
処理はすべてブラウザ内で完結するため、サーバー側の実装は不要。
  python3 build-filetools.py
"""
import json
import os

SITE = "https://free-bizdocs.com"
OUT = os.path.dirname(os.path.abspath(__file__))
V = "1"  # アセットのキャッシュバスター

PDFJS = (
    '<script src="/vendor/pdf-3.11.174.min.js"></script>'
)
PDFLIB = '<script src="/vendor/pdf-lib-1.17.1.min.js"></script>'
JSZIP = '<script src="/vendor/jszip-3.10.1.min.js"></script>'
XLSXJS = '<script src="/vendor/xlsx-0.18.5.full.min.js"></script>'

SAFE = ('<p class="ftsafe"><span class="dot"></span>'
        'ファイルはこの端末の中だけで処理します。サーバーへの送信・保存は一切ありません'
        '<a href="/no-upload" style="color:inherit;text-decoration:underline;margin-left:8px;font-weight:700">仕組み</a></p>')

UPICON = ('<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" '
          'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M12 16V4m0 0L7 9m5-5 5 5M4 17v2a1 1 0 0 0 1 1h14a1 1 0 0 0 1-1v-2"/></svg>')


def drop(label, sub, accept, multiple=True):
    return (
        '<label class="drop" id="drop">' + UPICON +
        '<b>' + label + '</b><span>' + sub + '</span>'
        '<span class="pick">ファイルを選ぶ</span>'
        '<input type="file" accept="' + accept + '"' + (' multiple' if multiple else '') + '>'
        '</label>'
    )


def runbar(hint):
    return (
        '<div class="prog" id="prog"><i></i></div>'
        '<div class="msg" id="msg"></div>'
        '<div class="runbar">'
        '<button class="btn btn-primary" id="run" disabled><span id="runlabel">実行</span></button>'
        '<span class="hint">' + hint + '</span>'
        '</div>'
    )


# ------------------------------------------------------------------ ツール定義
TOOLS = [
    {
        "slug": "pdf-merge",
        "nav": "PDF結合",
        "title": "PDF結合（無料・登録不要）｜複数のPDFを1つにまとめる",
        "desc": "複数のPDFファイルをドラッグ＆ドロップで並べ替えて、1つのPDFに結合。無料・登録不要、ファイルはブラウザ内だけで処理しサーバーに送信しません。枚数・容量の制限なし。",
        "h1": "複数のPDFを、<br>1つにまとめる。",
        "lead": "請求書と納品書、契約書の各ページ、スキャンして分かれてしまった書類。ドラッグして順番を決めるだけで、1つのPDFになります。アップロード不要・無料・登録不要。ファイルはあなたのブラウザから出ません。",
        "scripts": [PDFJS, PDFLIB, "/tools/filetools.js", "/tools/ft-merge.js"],
        "body": (
            SAFE +
            drop("PDFをここにドロップ", "複数まとめて選べます。あとから追加・並べ替えもできます。", "application/pdf,.pdf") +
            '<div id="empty"></div>'
            '<div class="ftbar" id="ftbar" style="display:none">'
            '<span class="lead" id="cnt"></span>'
            '<span class="acts">'
            '<button class="minibtn" id="byname">ファイル名順に並べる</button>'
            '<button class="minibtn warn" id="clear">すべて削除</button>'
            '</span></div>'
            '<div class="flist" id="flist" style="display:none"></div>' +
            runbar("上から順に結合されます。行をドラッグすると順番を変えられます。")
        ),
        "howto": [
            ("PDFをまとめて選ぶ", "ドロップするか「ファイルを選ぶ」から。複数回に分けて追加できます。"),
            ("順番を決める", "行をドラッグするか、矢印ボタンで入れ替えます。ファイル名順に自動で並べることもできます。"),
            ("結合してダウンロード", "ボタンを押すとすぐ1つのPDFになります。元のファイルは変更されません。"),
        ],
        "faq": [
            ("何ファイルまで結合できますか？", "枚数の上限は設けていません。処理はお使いの端末のメモリ内で行うため、実際の上限は端末の性能に依存します。数百ページ規模でも通常は問題なく処理できますが、動作が重い場合は何回かに分けてお試しください。"),
            ("ファイルはどこかにアップロードされますか？", "されません。このページのPDF処理はすべてブラウザ内のJavaScriptで完結しており、ファイルの中身がサーバーへ送信されることはありません。通信を切った状態（オフライン）でも、ページを開いたあとなら動作します。"),
            ("パスワード付きのPDFも結合できますか？", "パスワードで保護されたPDFは読み込めません。先に保護を解除したファイルをご用意ください。"),
            ("結合すると画質が落ちますか？", "落ちません。各ページのデータをそのままコピーして1つのファイルにまとめるため、再圧縮は行われず、文字は文字のまま（選択・検索できる状態）で保持されます。"),
            ("ページの順番を細かく入れ替えたいのですが", "ファイル単位ではなくページ単位で並べ替えたい場合は、結合後のPDFを<a href=\"/tools/pdf-split\">PDFの分割・ページ編集</a>で開くと、ページを1枚ずつドラッグして並べ替えられます。"),
        ],
    },
    {
        "slug": "pdf-split",
        "nav": "分割・ページ編集",
        "title": "PDFの分割・ページ削除・並べ替え・回転（無料・登録不要）",
        "desc": "PDFから必要なページだけ取り出す、不要なページを削除する、順番を入れ替える、向きを直す。サムネイルを見ながら操作でき、無料・登録不要。ファイルはブラウザ内だけで処理します。",
        "h1": "必要なページだけ、<br>思いどおりの並びで。",
        "lead": "ページを見ながら選んで、取り出す・消す・入れ替える・回す。1ページずつバラバラのPDFに分割することもできます。無料・登録不要、ファイルはあなたのブラウザから出ません。",
        "scripts": [PDFJS, PDFLIB, JSZIP, "/tools/filetools.js", "/tools/ft-split.js"],
        "body": (
            SAFE +
            drop("PDFをここにドロップ", "1ファイルを開いて、ページ単位で編集します。", "application/pdf,.pdf", multiple=False) +
            '<div id="empty"></div>'
            '<div class="ftbar" id="ftbar" style="display:none">'
            '<span class="lead" id="cnt"></span>'
            '<span class="acts">'
            '<button class="minibtn" id="selall">全選択／解除</button>'
            '<button class="minibtn" id="selodd">奇数ページ</button>'
            '<button class="minibtn" id="seleven">偶数ページ</button>'
            '<button class="minibtn" id="rotall">90°回す</button>'
            '<button class="minibtn warn" id="reset">最初の状態に戻す</button>'
            '</span></div>'
            '<div class="pgrid" id="pgrid" style="display:none"></div>'
            '<div id="opts" style="display:none">'
            '<div class="optrow">'
            '<div class="opt"><label for="mode">やりたいこと</label>'
            '<select id="mode">'
            '<option value="extract">選んだページを取り出す</option>'
            '<option value="remove">選んだページを削除する</option>'
            '<option value="order">今の並び・向きで保存する</option>'
            '<option value="each">1ページずつに分割する</option>'
            '<option value="every">Nページずつに分割する</option>'
            '</select></div>'
            '<div class="opt" id="everyrow" style="display:none"><label for="per">1ファイルあたりのページ数</label>'
            '<input type="number" id="per" value="2" min="1" max="500" style="width:110px"></div>'
            '<div class="opt"><label for="range">ページ番号で選ぶ</label>'
            '<div style="display:flex;gap:8px">'
            '<input type="text" id="range" placeholder="例： 1,3,5-8" style="width:170px">'
            '<button class="minibtn" id="applyrange">選択に反映</button>'
            '</div><small>カンマ区切り・ハイフンで範囲指定できます。</small></div>'
            '</div></div>' +
            runbar("サムネイルをクリックで選択、ドラッグで並べ替え。カード右上のボタンで1ページだけ回転・削除できます。")
        ),
        "howto": [
            ("PDFを開く", "ページのサムネイルが順に表示されます。ページ数が多いPDFでも、表示を待たずに操作を始められます。"),
            ("ページを選ぶ・並べ替える", "サムネイルをクリックで選択。ドラッグで並べ替え、カード右上のボタンで回転や削除ができます。"),
            ("やりたいことを選んで保存", "取り出す・削除する・この並びで保存する・分割する、から選んでダウンロードします。"),
        ],
        "faq": [
            ("分割したファイルはどう受け取れますか？", "2ファイル以上に分割した場合はZIPでまとめてダウンロードします。ファイル名には元のファイル名とページ番号が入るため、展開後もどのページか分かります。"),
            ("回転は保存したPDFにも反映されますか？", "反映されます。画面上の見た目だけでなく、PDFのページ回転情報として書き込むため、他のソフトで開いても同じ向きで表示されます。"),
            ("スキャンした書類の上下が逆でした。直せますか？", "直せます。すべてのページを選んでから「90°回す」を2回押すと180度回転します。特定のページだけ直したい場合は、そのページを選んでから回してください。"),
            ("ページを削除すると中身のデータも消えますか？", "削除したページの内容は新しいPDFに引き継がれません。ただし元のファイルは一切変更しないため、やり直したいときはもう一度読み込んでください。"),
            ("逆に複数のPDFをまとめたいのですが", "<a href=\"/tools/pdf-merge\">PDF結合</a>をお使いください。結合してからこのページで並べ替えると、複数ファイルをページ単位で自由に組み替えられます。"),
        ],
    },
    {
        "slug": "pdf-to-image",
        "nav": "PDF→画像",
        "title": "PDFを画像（JPG・PNG）に変換｜無料・登録不要",
        "desc": "PDFの各ページをJPGまたはPNG画像に変換。解像度（dpi）と画質を指定でき、必要なページだけの書き出しも可能。無料・登録不要、ファイルはブラウザ内だけで処理します。",
        "h1": "PDFのページを、<br>画像として取り出す。",
        "lead": "資料の1ページをブログに載せたい、チャットに貼りたい、サムネイルにしたい。解像度を選んでJPGかPNGで書き出せます。無料・登録不要、ファイルはあなたのブラウザから出ません。",
        "scripts": [PDFJS, JSZIP, "/tools/filetools.js", "/tools/ft-toimg.js"],
        "body": (
            SAFE +
            drop("PDFをここにドロップ", "ページを選ばなければ、全ページを書き出します。", "application/pdf,.pdf", multiple=False) +
            '<div id="empty"></div>'
            '<div class="ftbar" id="ftbar" style="display:none">'
            '<span class="lead" id="cnt"></span>'
            '<span class="acts"><button class="minibtn" id="selall">全選択／解除</button></span>'
            '</div>'
            '<div class="pgrid" id="pgrid" style="display:none"></div>'
            '<div id="opts" style="display:none"><div class="optrow">'
            '<div class="opt"><label for="fmt">形式</label>'
            '<select id="fmt"><option value="jpeg">JPG（写真・資料向き／軽い）</option>'
            '<option value="png">PNG（文字がくっきり／背景透過なし）</option></select></div>'
            '<div class="opt"><label for="dpi">解像度</label>'
            '<select id="dpi">'
            '<option value="96">96 dpi（画面表示用・最軽量）</option>'
            '<option value="150" selected>150 dpi（標準）</option>'
            '<option value="200">200 dpi（文字をはっきり）</option>'
            '<option value="300">300 dpi（印刷用・重い）</option>'
            '</select></div>'
            '<div class="opt" id="qrow"><label for="q">JPG画質</label>'
            '<div style="display:flex;align-items:center;gap:10px">'
            '<input type="range" id="q" min="50" max="100" value="90">'
            '<span class="rngval" id="qval">90%</span></div></div>'
            '</div></div>' +
            runbar("複数ページを書き出すとZIPでまとめてダウンロードします。")
        ),
        "howto": [
            ("PDFを開く", "各ページのサムネイルが表示されます。"),
            ("ページを選ぶ（任意）", "何も選ばなければ全ページを書き出します。必要なページだけクリックして選ぶこともできます。"),
            ("形式と解像度を決めて書き出す", "画面で見るだけなら150dpi、印刷に使うなら300dpiが目安です。"),
        ],
        "faq": [
            ("解像度（dpi）はどれを選べばいいですか？", "ブログやチャットに貼るなら96〜150dpiで十分です。文字を読ませたい資料なら200dpi、印刷に使うなら300dpiを選んでください。dpiを上げるほどファイルは大きく、処理も重くなります。"),
            ("JPGとPNG、どちらがいいですか？", "写真やグラフが多いページ、ファイルを軽くしたい場合はJPG。文字や細い線が多いページで、にじみを避けたい場合はPNGが向いています。なお、このツールのPNGは背景が白く塗られた状態で出力されます。"),
            ("ページ数が多いと止まりませんか？", "1ページずつ順に処理し、終わったページから画像データを解放しているため、ページ数が多くても動作します。ただし300dpiで数十ページを一度に書き出すと時間がかかるため、必要なページだけ選ぶことをおすすめします。"),
            ("逆に画像をPDFにしたいのですが", "<a href=\"/tools/image-to-pdf\">画像→PDF変換</a>をお使いください。複数の画像を1つのPDFにまとめられます。"),
        ],
    },
    {
        "slug": "image-to-pdf",
        "nav": "画像→PDF",
        "title": "画像（JPG・PNG）をPDFに変換｜無料・登録不要",
        "desc": "複数のJPG・PNG画像を並べ替えて1つのPDFに変換。A4などの用紙サイズ・向き・余白を指定できます。無料・登録不要、ファイルはブラウザ内だけで処理しサーバーに送信しません。",
        "h1": "写真やスキャン画像を、<br>1つのPDFに。",
        "lead": "スマホで撮った領収書、スキャンした書類、手書きのメモ。並べ替えてA4のPDFにまとめられます。提出用の書類づくりにそのまま使えます。無料・登録不要、ファイルはあなたのブラウザから出ません。",
        "scripts": [PDFLIB, "/tools/filetools.js", "/tools/ft-topdf.js"],
        "body": (
            SAFE +
            drop("画像をここにドロップ", "JPG・PNG・WebPなどに対応。複数まとめて選べます。", "image/*") +
            '<div id="empty"></div>'
            '<div class="ftbar" id="ftbar" style="display:none">'
            '<span class="lead" id="cnt"></span>'
            '<span class="acts">'
            '<button class="minibtn" id="byname">ファイル名順に並べる</button>'
            '<button class="minibtn warn" id="clear">すべて削除</button>'
            '</span></div>'
            '<div class="flist" id="flist" style="display:none"></div>'
            '<div id="opts" style="display:none"><div class="optrow">'
            '<div class="opt"><label for="fit">ページの作り方</label>'
            '<select id="fit">'
            '<option value="paper">決まった用紙サイズに収める</option>'
            '<option value="image">画像とぴったり同じサイズにする</option>'
            '</select></div>'
            '<div class="opt"><label for="paper">用紙サイズ</label>'
            '<select id="paper"><option value="a4" selected>A4</option><option value="a3">A3</option>'
            '<option value="a5">A5</option><option value="b5">B5</option><option value="letter">レター</option></select></div>'
            '<div class="opt"><label for="orient">向き</label>'
            '<select id="orient"><option value="auto" selected>画像に合わせる</option>'
            '<option value="portrait">たて</option><option value="landscape">よこ</option></select></div>'
            '<div class="opt" id="marginrow"><label for="margin">余白</label>'
            '<select id="margin"><option value="0">なし</option><option value="10" selected>10mm</option>'
            '<option value="15">15mm</option><option value="20">20mm</option></select></div>'
            '</div></div>' +
            runbar("上から順に1枚ずつページになります。行をドラッグすると順番を変えられます。")
        ),
        "howto": [
            ("画像をまとめて選ぶ", "ドロップするか「ファイルを選ぶ」から。複数回に分けて追加できます。"),
            ("順番と用紙を決める", "行をドラッグして並べ替え、A4などの用紙サイズ・向き・余白を選びます。"),
            ("PDFにしてダウンロード", "1枚が1ページになったPDFが作られます。"),
        ],
        "faq": [
            ("iPhoneで撮った写真（HEIC）は使えますか？", "ブラウザがHEICの表示に対応していないため、そのままでは読み込めません。iPhoneの「設定 → カメラ → フォーマット」で「互換性優先」を選ぶと、以降の撮影がJPEGで保存されます。撮影済みの写真は、共有や「ファイル」アプリ経由でJPEGに書き出してからお使いください。"),
            ("画質は落ちますか？", "JPGとPNGはデータをそのままPDFに埋め込むため、再圧縮による劣化はありません。WebPなど一部の形式は、PDFに埋め込める形式へ変換する都合で一度JPEG化されます。"),
            ("「画像とぴったり同じサイズ」とは何ですか？", "用紙に収めるのではなく、画像の大きさそのものをページサイズにする設定です。余白のない1枚絵のPDFを作りたいときに使います。印刷して提出する書類ならA4を選んでください。"),
            ("領収書を複数まとめて提出したいのですが", "撮影した領収書をまとめて追加し、A4・余白10mmでPDFにすると、そのまま印刷・提出できる形になります。日付順に並べたい場合は、ファイル名を日付にしてから「ファイル名順に並べる」を押すと簡単です。"),
        ],
    },
    {
        "slug": "pdf-stamp",
        "nav": "押印・署名",
        "title": "PDFに電子印鑑・手書き署名を押す（無料・登録不要）",
        "desc": "PDFに電子印鑑や手書き署名を、好きな位置・大きさで配置して保存。印影は電子印鑑ジェネレータで作ったものやお手持ちの画像が使えます。無料・登録不要、ファイルはブラウザ内だけで処理します。",
        "h1": "PDFに、印鑑と署名を。",
        "lead": "印刷して押してスキャンし直す手間をなくします。印影をドラッグして位置と大きさを決めるだけ。その場で手書きした署名も使えます。無料・登録不要、ファイルはあなたのブラウザから出ません。",
        "scripts": [PDFJS, PDFLIB, "/tools/filetools.js", "/tools/ft-stamp.js"],
        "body": (
            SAFE +
            drop("PDFをここにドロップ", "押印したいPDFを1つ開きます。", "application/pdf,.pdf", multiple=False) +
            '<div id="empty"></div>'
            '<div id="work" style="display:none">'
            # --- 素材 ---
            '<div class="optrow" style="align-items:flex-start">'
            '<div class="opt" style="min-width:150px"><label>押すもの</label>'
            '<div style="display:flex;align-items:center;gap:12px">'
            '<div id="preview" style="width:76px;height:76px;display:flex;align-items:center;justify-content:center;'
            'background:var(--mist-soft);border-radius:10px;box-shadow:inset 0 0 0 1px var(--mist)"></div>'
            '<div><div style="font-size:13px;font-weight:700" id="curlabel">未選択</div>'
            '<small id="sealnote" style="display:block;font-size:11.5px;color:var(--ink-mute);line-height:1.6;max-width:240px"></small>'
            '</div></div>'
            '<div style="display:flex;gap:8px;margin-top:10px;flex-wrap:wrap">'
            '<button class="minibtn" id="useseal">保存済みの印影を使う</button>'
            '<label class="minibtn" style="cursor:pointer">画像を選ぶ'
            '<input type="file" id="sealfile" accept="image/*" hidden></label>'
            '</div></div>'
            '<div class="opt"><label>その場で手書き署名</label>'
            '<canvas class="sigpad" id="pad"></canvas>'
            '<div style="display:flex;gap:8px;align-items:center;margin-top:8px;flex-wrap:wrap">'
            '<input type="color" id="sigcolor" value="#101828" style="width:36px;height:32px;border:1px solid var(--mist);border-radius:8px;background:#fff;padding:2px">'
            '<select id="sigwidth" style="font:inherit;font-size:13px;border:1.5px solid var(--mist);border-radius:8px;padding:6px 8px">'
            '<option value="2">細い</option><option value="3.2" selected>ふつう</option><option value="5">太い</option></select>'
            '<button class="minibtn" id="paduse">この署名を使う</button>'
            '<button class="minibtn warn" id="padclear">消す</button>'
            '</div></div>'
            '</div>'
            # --- 配置設定 ---
            '<div class="optrow" style="border-top:1px solid var(--mist);margin-top:4px">'
            '<div class="opt"><label for="size">置くときの大きさ</label>'
            '<select id="size"><option value="15">15mm（小）</option><option value="20" selected>20mm（実印くらい）</option>'
            '<option value="25">25mm</option><option value="30">30mm（角印くらい）</option><option value="45">45mm（署名向き）</option></select></div>'
            '<div class="opt"><label for="opacity">濃さ</label>'
            '<div style="display:flex;align-items:center;gap:10px">'
            '<input type="range" id="opacity" min="30" max="100" value="100">'
            '<span class="rngval" id="opval">100%</span></div></div>'
            '<div class="opt" style="align-self:flex-end"><button class="btn btn-ghost" id="place" disabled style="min-height:44px">このページに置く</button></div>'
            '<div class="opt" style="align-self:flex-end"><span class="lead" id="cnt" style="font-size:13px;color:var(--ink-soft)"></span>'
            '<button class="minibtn warn" id="clearmarks" disabled>配置をすべて消す</button></div>'
            '</div>'
            # --- ページ ---
            '<div class="stage"><div class="sheet" id="sheet"></div></div>'
            '<div class="pagenav">'
            '<button class="minibtn" id="prev">← 前のページ</button>'
            '<span id="pgno">1 / 1</span>'
            '<button class="minibtn" id="next">次のページ →</button>'
            '</div>'
            '</div>' +
            runbar("置いた印影はドラッグで移動、右下の丸をドラッグで拡大・縮小、左上の×で削除できます。")
        ),
        "howto": [
            ("PDFと印影を用意する", "PDFを開き、押すものを選びます。<a href=\"/inkan\">電子印鑑ジェネレータ</a>で作って保存した印影はワンクリックで呼び出せます。手持ちの印影画像（背景透過PNGが最適）も使えます。"),
            ("ページの上に置く", "「このページに置く」を押すと印影が現れます。ドラッグで位置を、右下の丸で大きさを調整します。複数ページに押す場合はページを送って同じ操作を繰り返します。"),
            ("保存する", "配置したとおりにPDFへ焼き込んで保存します。元のファイルは変更されません。"),
        ],
        "faq": [
            ("この押印に法的な効力はありますか？", "これは紙に押した印鑑と同じ見た目を再現する、いわゆる「印影画像の貼り付け」です。本人性を技術的に証明する電子署名（電子署名法が定めるもの）ではありません。社内の確認印や、取引先から印影入りPDFを求められた場合の実務的な用途を想定しています。契約の成立に電子署名が必要な場面では、電子契約サービスをご利用ください。"),
            ("印影の背景が白く四角く残ってしまいます", "背景が透過されていない画像を使っている可能性があります。<a href=\"/inkan\">電子印鑑ジェネレータ</a>で作った印影は背景が透過されたPNGなので、下の文字が透けて自然に仕上がります。お手持ちの画像を使う場合は、背景を透過したPNGをご用意ください。"),
            ("複数のページに同じ印鑑を押せますか？", "押せます。ページを送りながら「このページに置く」を繰り返してください。配置した数は画面に表示され、保存時にまとめて反映されます。"),
            ("手書き署名はマウスでも書けますか？", "書けます。スマートフォンやタブレットなら指やペンで、パソコンならマウスで書けます。書いたあと周囲の余白は自動で切り詰められ、背景が透過されたPNGとして扱われます。"),
            ("押印したPDFにパスワードをかけたいのですが", "このツールではパスワードの設定はできません。ブラウザ内で暗号化PDFを書き出す処理に対応していないためです。パスワードが必要な場合は、Acrobatなどのソフトか、ファイル送信サービスのパスワード機能をご利用ください。"),
        ],
    },
    {
        "slug": "image-convert",
        "nav": "画像変換・圧縮",
        "title": "画像の形式変換・リサイズ・圧縮（JPG・PNG・WebP）｜無料・登録不要",
        "desc": "JPG・PNG・WebPの相互変換と、リサイズ・圧縮をまとめて実行。何%軽くなったかを表示します。無料・登録不要、画像はブラウザ内だけで処理しサーバーに送信しません。",
        "h1": "画像を、軽く。<br>必要な形式に。",
        "lead": "メールに添付できない、サイトが重い、指定の形式じゃない。形式変換とリサイズ・圧縮をまとめて片付けます。何%軽くなったかもその場で分かります。無料・登録不要、画像はあなたのブラウザから出ません。",
        "scripts": [JSZIP, "/tools/filetools.js", "/tools/ft-imgconv.js"],
        "body": (
            SAFE +
            drop("画像をここにドロップ", "JPG・PNG・WebPなど。複数まとめて処理できます。", "image/*") +
            '<div id="empty"></div>'
            '<div class="ftbar" id="ftbar" style="display:none">'
            '<span class="lead" id="cnt"></span>'
            '<span class="acts"><button class="minibtn warn" id="clear">すべて削除</button></span></div>'
            '<div class="flist" id="flist" style="display:none"></div>'
            '<div id="opts" style="display:none"><div class="optrow">'
            '<div class="opt"><label for="fmt">変換後の形式</label>'
            '<select id="fmt"><option value="jpeg" selected>JPG</option><option value="png">PNG</option>'
            '<option value="webp">WebP（軽い・Web向き）</option></select></div>'
            '<div class="opt" id="qrow"><label for="q">画質</label>'
            '<div style="display:flex;align-items:center;gap:10px">'
            '<input type="range" id="q" min="40" max="100" value="85">'
            '<span class="rngval" id="qval">85%</span></div></div>'
            '<div class="opt"><label for="resize">大きさ</label>'
            '<select id="resize"><option value="none" selected>そのまま</option>'
            '<option value="long">長辺を指定</option><option value="width">幅を指定</option>'
            '<option value="pct">割合（%）で指定</option></select></div>'
            '<div class="opt" id="wrow" style="display:none"><label for="rval">値</label>'
            '<input type="number" id="rval" value="1600" min="1" max="20000" style="width:120px">'
            '<small>長辺・幅はpx、割合は%。元より大きくはしません。</small></div>'
            '<div class="opt" id="bgrow"><label for="bg">透過部分の色</label>'
            '<input type="color" id="bg" value="#ffffff" style="width:52px;height:40px;border:1.5px solid var(--mist);border-radius:10px;background:#fff;padding:3px">'
            '<small>JPGは透過を保持できないため、この色で塗られます。</small></div>'
            '</div></div>'
            '<div class="results" id="results"></div>' +
            runbar("2枚以上はZIPでまとめてダウンロードします。1枚ずつ個別に保存することもできます。")
        ),
        "howto": [
            ("画像をまとめて選ぶ", "何枚でも一度に処理できます。"),
            ("形式・画質・大きさを決める", "Webに載せるならWebPか画質80%前後のJPG、長辺1600pxあたりが目安です。"),
            ("変換して保存", "何%軽くなったかが1枚ずつ表示されます。まとめてZIPでも、1枚ずつでも保存できます。"),
        ],
        "faq": [
            ("どのくらい軽くなりますか？", "元の画像によりますが、スマートフォンで撮った写真を長辺1600px・画質85%のJPGにすると、数MBが数百KBになることが多く、体感では7〜9割減になります。実際の削減率は変換後に1枚ずつ表示されます。"),
            ("WebPを選べない場合があるのはなぜですか？", "WebPでの書き出しに対応していないブラウザでは、その選択肢を使えないようにしています。Safariの古いバージョンなどが該当します。JPGかPNGをお選びください。"),
            ("PNGの画質スライダーが出ません", "PNGは元の色をそのまま保持する形式で、画質を落として軽くする仕組みを持たないためです。PNGで軽くしたい場合は、大きさ（px）を小さくしてください。"),
            ("透過PNGをJPGにしたら背景が黒くなりました", "JPGは透明を扱えないため、透過部分を何かの色で塗る必要があります。「透過部分の色」で白などを指定してください。既定は白です。"),
            ("画像をPDFにもしたいのですが", "<a href=\"/tools/image-to-pdf\">画像→PDF変換</a>をお使いください。ここで軽くしてからPDFにすると、ファイルサイズを抑えられます。"),
        ],
    },
    {
        "slug": "csv-excel",
        "nav": "CSV⇄Excel",
        "title": "CSVとExcel（xlsx）の相互変換｜文字化けしない・無料・登録不要",
        "desc": "CSVをExcel（.xlsx）に、ExcelをCSVに変換。Shift_JISの自動判別と、Excelで開いても文字化けしないBOM付きUTF-8での出力に対応。無料・登録不要、ブラウザ内だけで処理します。",
        "h1": "CSVとExcelを、<br>文字化けさせずに行き来する。",
        "lead": "ダウンロードしたCSVをExcelで開いたら文字化けした、逆にCSVで渡したら読めないと言われた。文字コードを自動で見分けて、相手の環境で開ける形に変換します。無料・登録不要、ファイルはあなたのブラウザから出ません。",
        "scripts": [XLSXJS, JSZIP, "/tools/filetools.js", "/tools/ft-sheet.js"],
        "body": (
            SAFE +
            drop("CSVまたはExcelをここにドロップ",
                 "CSV・TSV・Excel（.xlsx / .xls / .xlsm）・ODS に対応。",
                 ".csv,.tsv,.txt,.xlsx,.xls,.xlsm,.ods", multiple=False) +
            '<div id="empty"></div>'
            '<div class="ftbar" id="ftbar" style="display:none">'
            '<span class="lead" id="cnt"></span></div>'
            '<div class="sheettabs" id="tabs" style="display:none"></div>'
            '<div class="tprev" id="tprev" style="display:none"></div>'
            '<div id="opts" style="display:none"><div class="optrow">'
            '<div class="opt"><label for="to">変換先</label>'
            '<select id="to"><option value="xlsx" selected>Excel（.xlsx）</option>'
            '<option value="csv">CSV（カンマ区切り）</option>'
            '<option value="tsv">タブ区切り（.txt）</option></select></div>'
            '<div class="opt" id="encrow" style="display:none"><label for="enc">文字コード</label>'
            '<select id="enc"><option value="bom" selected>UTF-8（BOM付き・Excelで文字化けしない）</option>'
            '<option value="plain">UTF-8（BOMなし・システム取込向き）</option></select></div>'
            '<div class="opt" id="allrow" style="display:none"><label>複数シート</label>'
            '<label style="display:flex;align-items:center;gap:8px;font-size:13.5px;font-weight:600;color:var(--ink-soft)">'
            '<input type="checkbox" id="allsheets" style="width:17px;height:17px;accent-color:var(--ai)">'
            '全シートをまとめて出力（ZIP）</label></div>'
            '</div></div>' +
            runbar("表示は先頭200行までのプレビューです。保存されるのは全件です。")
        ),
        "howto": [
            ("ファイルを開く", "CSVは文字コード（UTF-8 / Shift_JIS）を自動で判別します。判別結果は画面に表示されます。"),
            ("中身を確認する", "先頭200行をプレビュー表示します。Excelファイルで複数シートがある場合はタブで切り替えられます。"),
            ("変換先を選んで保存", "CSVで出力するときは、Excelで開く予定ならBOM付きUTF-8を選んでください。"),
        ],
        "faq": [
            ("CSVをExcelで開くと文字化けするのはなぜですか？", "ExcelはBOM（ファイル先頭の目印）がないUTF-8のCSVを、環境によってはShift_JISとして解釈するためです。このツールでCSVを出力するときに「UTF-8（BOM付き）」を選ぶと、Excelでダブルクリックしてもそのまま正しく開けます。"),
            ("Shift_JISのCSVも読めますか？", "読めます。まずUTF-8として解釈を試み、成立しない場合にShift_JISとして読み直します。どちらとして読んだかは画面に表示されるので、万一おかしければ元ファイルの文字コードをご確認ください。"),
            ("Shift_JISで書き出すことはできますか？", "できません。出力はUTF-8（BOMの有無を選択）のみです。文字化けの原因の多くはBOMの有無で解決するため、まずBOM付きをお試しください。なお、Excelで開いたあと「CSV（カンマ区切り）」で保存し直すと、Shift_JISのCSVとして保存できます。"),
            ("数式やセルの色は保持されますか？", "ExcelからCSVへの変換では、数式は計算結果の値になり、書式や色は失われます。これはCSVという形式が値だけを持つためで、このツール固有の制限ではありません。CSVからExcelへの変換では、値がそのままセルに入ります。"),
            ("作った表から請求書を作れますか？", "品目や金額をまとめた表があるなら、<a href=\"/invoice\">無料の請求書作成ツール</a>で請求書に仕上げられます。消費税と源泉徴収も自動計算され、日本語PDFで出力できます。"),
        ],
    },
]

NAVLINKS = [(t["slug"], t["nav"]) for t in TOOLS]


def ftnav(active):
    out = ['<nav class="ftnav" aria-label="ファイルツール">']
    for slug, label in NAVLINKS:
        cur = ' aria-current="page"' if slug == active else ''
        out.append('<a href="/tools/' + slug + '"' + cur + '>' + label + '</a>')
    out.append('</nav>')
    return ''.join(out)


def page(t):
    url = SITE + "/tools/" + t["slug"] + "/"
    faq_ld = {
        "@type": "FAQPage",
        "mainEntity": [
            {"@type": "Question", "name": q,
             "acceptedAnswer": {"@type": "Answer", "text": a}}
            for q, a in t["faq"]
        ],
    }
    ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebApplication",
                "name": t["nav"] + "｜Free BizDoc",
                "url": url,
                "applicationCategory": "BusinessApplication",
                "operatingSystem": "Web",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "JPY"},
                "publisher": {"@type": "Organization", "name": "Free BizDoc", "url": SITE + "/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "ビジネス計算ツール", "item": SITE + "/tools/"},
                    {"@type": "ListItem", "position": 2, "name": t["nav"], "item": url},
                ],
            },
            faq_ld,
        ],
    }

    howto = '<div class="howto"><b>使い方</b><ul>' + ''.join(
        '<li><b>' + str(i + 1) + '. ' + h[0] + '</b>　' + h[1] + '</li>'
        for i, h in enumerate(t["howto"])
    ) + '</ul><p class="note">このページの処理はすべてブラウザ内（あなたの端末のJavaScript）で動いています。ページを一度開いたあとは、通信を切っても動作します。</p></div>'

    faq = '<section class="container sec"><h2>よくある質問</h2><div class="faq">' + ''.join(
        '<details><summary><span class="q">Q</span>' + q + '</summary><div class="a">' + a + '</div></details>'
        for q, a in t["faq"]
    ) + '</div></section>'

    scripts = ''.join(
        s if s.startswith('<script') else '<script src="' + s + '?v=' + V + '"></script>'
        for s in t["scripts"]
    )

    return '''<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>''' + t["title"] + ''' by Free BizDoc</title>
<meta name="description" content="''' + t["desc"] + '''">
<link rel="canonical" href="''' + url + '''">
<meta property="og:type" content="website"><meta property="og:url" content="''' + url + '''"><meta property="og:title" content="''' + t["title"] + ''' by Free BizDoc"><meta property="og:description" content="''' + t["desc"] + '''"><meta property="og:image" content="''' + SITE + '''/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#16213A">
<link rel="icon" href="''' + SITE + '''/favicon.ico">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Shippori+Mincho+B1:wght@700;800&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/tools/calc.css?v=1">
<link rel="stylesheet" href="/tools/filetools.css?v=''' + V + '''">
<script type="application/ld+json">''' + json.dumps(ld, ensure_ascii=False) + '''</script>
</head>
<body>
<header class="header"><div class="container">
  <a class="wordmark" href="/tools">無料ビジネスツール<small>by Free BizDoc</small></a>
  <nav class="hnav" aria-label="ツール一覧"><a href="/tools">計算ツール</a><a href="/tools/pdf-merge">PDF結合</a><a href="/tools/pdf-split">分割・編集</a><a href="/tools/pdf-stamp">押印</a><a href="/tools/image-convert">画像変換</a><a href="/tools/templates">テンプレート</a></nav>
</div></header>
<main>
<div class="container"><p class="crumb"><a href="/">Free BizDoc</a> › <a href="/tools">ツール</a> › ''' + t["nav"] + '''</p></div>
<section class="container top">
  <p class="kicker">無料・登録不要・ファイルは端末内で処理</p>
  <h1>''' + t["h1"] + '''</h1>
  <p>''' + t["lead"] + '''</p>
  ''' + ftnav(t["slug"]) + '''
</section>
<section class="container">
  <div class="ftwrap"><div class="ftbody">''' + t["body"] + '''</div></div>
  ''' + howto + '''
</section>
''' + faq + '''
<section class="container sec"><h2>他のツール</h2>
  <div class="others">
''' + ''.join(
        '<a class="oc" href="/tools/' + o["slug"] + '"><b>' + o["nav"] + '</b><span>' +
        o["desc"].split('。')[0] + '。</span><span class="go">使ってみる</span></a>'
        for o in TOOLS if o["slug"] != t["slug"]
    ) + '''
  </div>
</section>
<section class="container bridge">
  <div><p class="kicker">書類そのものを作るなら</p><h2>請求書・見積書も、登録なしで。</h2><p>Free BizDoc なら、インボイス対応の請求書・見積書・納品書・領収書・発注書を無料でPDFにできます。消費税と源泉徴収は自動計算、日本語フォントを埋め込むので文字化けしません。</p></div>
  <div class="acts"><a class="btn btn-primary" href="/invoice">請求書を無料で作る</a><a class="btn btn-ghost" href="/">作れる書類を見る</a></div>
</section>
</main>
<footer class="footer"><div class="container">
  <a class="wordmark" href="/tools" style="color:#fff">無料ビジネスツール<small style="color:rgba(255,255,255,.5)">by Free BizDoc</small></a>
  <div class="links">''' + ''.join(
        '<a href="/tools/' + s + '">' + n + '</a>' for s, n in NAVLINKS
    ) + '''<a href="/tools">計算ツール</a><a href="/no-upload">アップロードしない仕組み</a><a href="/">Free BizDoc</a><a href="/privacy">プライバシーポリシー</a></div>
  <p class="dis">ファイルはお使いのブラウザ内でのみ処理され、サーバーへ送信・保存されることはありません。処理できるファイルの大きさは端末の性能に依存します。© 2026 Free BizDoc</p>
</div></footer>
''' + scripts + '''
</body>
</html>'''


def main():
    for t in TOOLS:
        path = os.path.join(OUT, "tools", t["slug"] + ".html")
        with open(path, "w", encoding="utf-8") as f:
            f.write(page(t))
        print("wrote", os.path.relpath(path, OUT))
    print("done:", len(TOOLS), "pages")


if __name__ == "__main__":
    main()
