# Free BizDoc の立ち位置（2026-12 案）

## ひとことで
「ビジネス書類の作成から押印・PDFの整理・インボイス番号の確認まで、ファイルをサーバーに送らずに1か所で終わる」

## なぜこれか
- 請求書だけ: フリパレ（登録不要・ローカル保存）、DocFlip、BizDocPro が同じ訴求。単体では差が出ない。
- 電子印鑑だけ: hanko-maker.jp ほか「登録不要・送信しない・透過PNG」が上位。単体では差が出ない。
- PDF結合・分割だけ: iLovePDF 等はサーバー処理。送信しない系はあるが書類作成とはつながっていない。
- 束ねると FBD だけ: 作る（請求書ほか12種）→ 押す（電子印鑑・PDF押印）→ まとめる（結合・分割・画像変換・CSV）→ 確かめる（国税庁で登録番号照会）を、無料・登録不要・送信なしで一続きにできる。
- 境目を正直に書く（/no-upload の表）。PDF作成時のIP確認、番号照会、PROのサーバー保存は「届きます」と明記。

## 守る既存方針
- 収益の柱は PRO（保存・取引先・入金管理）。「データを預けて使う機能」として説明する。
- 業務書類ページにアフィリエイトを置かない。
- 公開ペース（JA週2・EN週1）を上げない。noindex にした定型ページを戻さない。
- title / description は回復期間中のため変えない（本文と見出しのみ変更）。

## 今回の変更（ブランチ feat/positioning-no-upload）
- トップ: H1を「ビジネス書類をサーバーに送らず、無料でPDFに」に（「ビジネス書類」の語は残す）。リード文を作成→押印→PDF→番号確認の流れに。タグ「日本語PDF即ダウンロード」→「ファイルを送信しない」（/no-upload へ）。
- トップ「作って終わり、じゃない」: 2枚→4枚（押印・PDFまとめ、登録番号の国税庁照会を追加）。
- 料金: 見出し下の説明を「無料＝送らず端末で処理／PRO＝預けて管理」に。
- /no-upload: 発行枚数のIP確認が請求書系にもある事実を追記、番号照会の行を追加（正確さの修正）。

# ディレクトリ登録キット（アカウント作成・送信は さね さん）

共通
- 名前: Free BizDoc
- URL: https://free-bizdocs.com/
- 価格: Free（PRO 月¥2,000〜、1日パス ¥500）
- カテゴリ: Invoicing / PDF tools / Productivity / Privacy

## Product Hunt（https://www.producthunt.com/ → Submit）
- Tagline（60字以内）: Japanese business docs & PDF tools that never upload your files
- Description:
  Free BizDoc makes Japanese invoices, quotes and receipts (インボイス-ready, withholding tax auto-calculated), lets you stamp a digital hanko onto PDFs, merge/split PDFs and convert images or CSV, and checks invoice registration numbers against the National Tax Agency — all in the browser. File contents never leave your device; you can test it by turning Wi-Fi off. No sign-up. Paid plan only if you want to save documents and track clients and payments.
- 最初のコメント案: なぜ「送らない」にしたか（社外秘・個人情報の書類を扱う個人事業主向け）と、通信を切るテストの紹介。
- 手順: アカウント作成 → Submit a product → URL入力 → Tagline/Description/画像（トップ・PDF押印・番号チェッカーの画面）→ 公開日を選ぶ。

## SaaSHub（https://www.saashub.com/ → Submit a product）
- 短い説明: Free Japanese invoice maker and PDF toolkit that processes everything in your browser — no uploads, no sign-up.
- 比較先に入れる: Furipare, iLovePDF, Smallpdf, Misoca
- 手順: アカウント作成 → Submit → 製品ページ確認後に alternatives を追加。

## AlternativeTo（https://alternativeto.net/ → Add application）
- Alternative to: iLovePDF, Smallpdf, Misoca, Board
- 説明: 上の Product Hunt の Description を短くしたもの。Tags: privacy, offline, pdf, invoice, japanese。
- 手順: アカウント作成 → Add application → 審査待ち（数日）。

## 日本語の紹介文（国内サイト・SNS用、120字）
請求書・見積書の作成から、電子印鑑の押印、PDFの結合・分割、インボイス登録番号の確認まで。ファイルをサーバーに送らず、ブラウザの中だけで終わる無料ツールです。登録不要。
