# Nothing & CMF by Nothing 完全製品・デザイン図鑑 (Japan Official Encyclopedia)

本ドキュメントは、Nothing Technology 日本公式サイト（[https://jp.nothing.tech/](https://jp.nothing.tech/)）を起点に、サイトマップ・全コレクション・各製品ページ（JSON-LD / 仕様表）・OSロードマップ・公式サポート製品一覧までを網羅的に辿って構築したオープンソース製品・インダストリアルデザイン図鑑です。

* **調査基準日**: 2026年12月23日（JST）
* **起点ドメイン**: [https://jp.nothing.tech/](https://jp.nothing.tech/)
* **収録対象総数**: **全64製品**
  * **第1部（現行ストア＆製品サイトマップ収録）**: **全30製品**（`/sitemap/products/1.xml` 登録30件 ＝ `/collections/shop-all` 公開27件 ＋ サイトマップ残存の在庫切れ3件）
  * **第2部（公式サポート・OS対象表・外部チャネル・歴代アーカイブ収録）**: **全34製品**（`/pages/contact-support`、`/pages/support-product-help`、`/nothing-os`、公式フッター `Essential` から到達可能な国内EC専売モデル・最新グローバル発表機・販売終了レガシー製品・純正電源／ケーブル／ケース類）
* **表記ポリシー**: 価格（税込円表記）・カラー名・寸法・重量・仕様値は公式サイトおよび一次発表情報に基づく検証値のみを記載し、公式未公表項目は推測せず `公式未公表` と明記しています。

## 1. Nothing & CMF デザインシステム総論 (Industrial & Digital Design System)

Nothingのプロダクト群は、単なるガジェットの集合ではなく、ハードウェアの内部構造・光・物理操作子・タイポグラフィ・OS体験を一貫した文法で統合したデザインシステムとして設計されています。サブブランドである **CMF by Nothing** はその設計思想を「色彩（Color）・素材（Material）・仕上げ（Finish）」および「ユーザー主導のモジュラー構造」へと展開しています。

### 1.1 インダストリアルデザインの5原則

| 原則 | Nothing メインラインの実装 | CMF by Nothing ラインの実装 | 代表プロダクト |
| :--- | :--- | :--- | :--- |
| **1. 構造の透明性 (Transparency & Geometric Grouping)** | 基板・フレキシブルケーブル・コイル・アンテナを隠さず露出させつつ、地下鉄路線図のように機能ブロックを幾何学的な「島」へ整理して視覚ノイズを排除。 | 透明パーツをダイヤル外周などのアクセントに留め、牛乳パック型（Speaker M/S）やピルケース／スクエア型など親しみやすい幾何学造形を採用。 | Phone (1)〜(4a) Pro, Ear (3), Nothing Labcoat / CMF Speaker M・S |
| **2. 光による非言語UI (Glyph Architecture)** | 画面を見ずに着信・タイマー・音量・配車進捗を把握する背面LEDインターフェース。ストリップ型からドットマトリクス型・高輝度バー型へと進化。 | 過度なLED装飾を省き、物理ダイヤルや交換式パーツによる触覚的カスタマイズへコストを集中。 | Phone (3) [489 LED Matrix], Phone (4a) Pro [137 LED Matrix], Phone (4a) [63 LED Bar], Phone (4b) [45 LED Bar] |
| **3. 触覚的な物理操作子 (Tactile Physical Controls)** | タッチ誤操作を排したヘッドホンの **Roller**（音量回転）・**Paddle**（曲送りパドル）・**Flat EQスイッチ**、スマホ側面の **Essential Key**、イヤホンケースの **`TALK` / `RECORD` ボタン**。 | ケース一体型の回転＆押下式 **Smart Dial**、音質をリアルタイム調整する物理フェーダー **Energy Slider**、**3Dプリンター自作対応ノブ**。 | Headphone (1) Pro, Ear (3), Ear (note) / CMF Headphone Pro, CMF Buds Pro 2, CMF Clip Pro |
| **4. モジュラー性と修理・交換可能性 (Modularity)** | 交換用保護ガラスやケース同梱による長期使用設計（Phone (3)で最大7年セキュリティ更新）。 | ツイスト着脱式イヤークッション、ステンレスネジ＆Accessory Pointによる背面カバー／カードホルダー装着、交換可能フロントパネル＆ウォッチベゼル。 | CMF Phone 1, CMF Headphone Pro, CMF Speaker M・S, CMF Watch Pro 2 |
| **5. 再生素材と環境負荷開示 (Material Honesty & CO2e)** | 製品ページごとにカーボンフットプリント（例：Phone (4a) Pro で `50.5 kg CO2e`）を開示。100%再生アルミニウム、100%再生スズ基板、GRS認証透明リップストップナイロンを採用。 | ヴィーガンレザー、液体シリコン、バイオファイバー振動板、プラスチックフリー生分解性パッケージを展開。 | Phone (4a) Pro, Phone (3a), Nothing Cap / Labcoat / Hoodie |

### 1.2 Glyph インターフェースの世代進化

| 世代・呼称 | 採用モデル | ハードウェア構成 | 主なUX機能 |
| :--- | :--- | :--- | :--- |
| **第1〜2世代 Glyph Interface** | Phone (1), Phone (2), Phone (2a), Phone (2a) Plus, Phone (3a), Phone (3a) Pro | 背面の発光ストリップ群（Phone (1) 約900 LED、Phone (2) 11ストリップ／33ゾーン、Phone (2a) カメラ周囲3ストリップ） | 着信パターン識別、Glyph Timer、音量インジケーター、Uber／Googleカレンダー進捗バー、カメラリング補助光 |
| **Glyph Matrix（フラッグシップ／Pro系）** | Phone (3), Phone (4a) Pro | ドットマトリクス配列LED（Phone (3): **489個 Micro LED**、Phone (4a) Pro: **137個 ミニLED**） | ピクセルアニメーション、文字・アイコン通知、カウントダウン、カスタムウィジェット連動 |
| **Glyph Bar（高輝度バー系）** | Phone (4a), Phone (4b) | 右側面に配置された高輝度ミニLEDバー（Phone (4a): **63個 ミニLED**［従来比輝度+40%］、Phone (4b): **45個 ミニLED**［同+30〜40%］） | 日中屋外での視認性を高めた段階発光プログレスバー、着信・メッセージ・カメラカウントダウン表示 |

### 1.3 カラー＆マテリアル・トークンと Nothing OS 5.0 ソフトウェア文法

* **Nothing カラーパレット**: 基調色は `White`・`Black`・`Milk`・`Silver` の無彩色モノトーン。アクセントとして録音インジケーターや右耳（R）マーカーに象徴的なレッドドットを配し、`Ear (a)`・`Ear (3a)`・`Headphone (a)`・`Phone (4a)` シリーズでは原色系の `Yellow`・`Pink`・`Blue` を透明外装の内側に封入して奥行きを演出しています。
* **CMF カラーパレット**: インダストリアルデザインの象徴色である `Orange` をシグネチャーとし、`Turquoise`・`Light Green`・`Coral`・`Light Blue`・`Dark Grey`・`Light Grey` をマット樹脂・金属・ヴィーガンレザーに適用しています。
* **Nothing OS 5.0（Android 17ベース）のUIデザイン**:
  * **タイポグラフィ＆時計フェイス**: システム全体に **Geist** フォントを統合し、大胆でポップな `Gooey` 時計フェイスと、ハードウェア設計図に着想を得た高密度情報表示 `Micrographics` 時計フェイスを採用。
  * **ホーム画面＆デジタルウェルビーイング**: 壁紙連動カラー、ティントアイコン、透明ウィジェット、写真からステッカーを作る `Collector`、スマホを置いた瞬間からオフライン時間を計測する `Away Time`、ホーム直結の `Glyph Timer` を搭載。
  * **Essential AI エコシステム**: 物理 `Essential Key` や `Ear (3)` の `Super Mic` と連携する **Essential Space**（自動分類 `Smart Collections`、**MCP (Model Context Protocol)** 対応による外部AIツールとの安全な情報連携、100言語超のリアルタイム文字起こし `Essential Voice`、自然言語からホーム画面ミニアプリを生成するノーコード機能 `Essential Apps Builder`）。

## 2. 現行ストア＆製品サイトマップ 全30製品マスターインデックス

`https://jp.nothing.tech/sitemap/products/1.xml` に登録されている全30製品の横断一覧です（2026年12月23日時点。うち27製品が `/collections/shop-all` に表示、末尾の `※` 付き3製品が在庫切れのためサイトマップのみに存在する公式製品ページです）。

| ID | 製品名（公式表記） | ブランド | カテゴリ | ストア状態 | 通常価格（税込） | セール価格（税込） | 公式製品URL |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| **P-01** | Phone (4a) Pro | Nothing | スマートフォン | 現行販売中 | ¥79,800 | 対象外 | [phone-4a-pro](https://jp.nothing.tech/products/phone-4a-pro) |
| **P-02** | Phone (4a) | Nothing | スマートフォン | 現行販売中 | ¥58,800〜 | 対象外 | [phone-4a](https://jp.nothing.tech/products/phone-4a) |
| **P-03** | Phone (4b) | Nothing | スマートフォン | 現行販売中 | ¥59,800 | 対象外 | [phone-4b](https://jp.nothing.tech/products/phone-4b) |
| **P-04** | Phone (3) | Nothing | スマートフォン | ホリデーセール中 | ¥124,800〜 | **¥99,800〜** | [phone-3](https://jp.nothing.tech/products/phone-3) |
| **P-05** | Phone (3a) Lite | Nothing | スマートフォン | 現行販売中 | ¥42,800 | 対象外 | [phone-3a-lite](https://jp.nothing.tech/products/phone-3a-lite) |
| **P-06** | Phone (3a) | Nothing | スマートフォン | セール対象・在庫切れ | ¥47,800〜 | **¥39,800〜** | [phone-3a](https://jp.nothing.tech/products/phone-3a) |
| **P-07** | Phone (2a) | Nothing | スマートフォン | 現行販売中 | ¥55,800〜 | 対象外 | [phone-2a](https://jp.nothing.tech/products/phone-2a) |
| **H-01** | Headphone (1) Pro | Nothing | ヘッドホン | 現行販売中 | ¥64,800 | 対象外 | [headphone-1-pro](https://jp.nothing.tech/products/headphone-1-pro) |
| **H-02** | Headphone (1) | Nothing | ヘッドホン | 現行販売中 | ¥39,800 | 対象外 | [headphone-1](https://jp.nothing.tech/products/headphone-1) |
| **H-03** | Headphone (a) | Nothing | ヘッドホン | ホリデーセール中 | ¥27,800 | **¥19,800** | [headphone-a](https://jp.nothing.tech/products/headphone-a) |
| **H-04** | CMF Headphone Pro | CMF by Nothing | ヘッドホン | 現行販売中 | ¥15,800 | 対象外 | [cmf-headphone-pro](https://jp.nothing.tech/products/cmf-headphone-pro) |
| **E-01** | Ear (3) | Nothing | 完全ワイヤレス | 現行販売中 | ¥25,800 | 対象外 | [ear-3](https://jp.nothing.tech/products/ear-3) |
| **E-02** | Ear (3a) | Nothing | 完全ワイヤレス | ホリデーセール中 | ¥15,800 | **¥13,800** | [ear-3a](https://jp.nothing.tech/products/ear-3a) |
| **E-03** | Ear | Nothing | 完全ワイヤレス | 現行販売中 | ¥19,800 | 対象外 | [ear](https://jp.nothing.tech/products/ear) |
| **E-04** | Ear (a) | Nothing | 完全ワイヤレス | ホリデーセール中 | ¥12,800 | **¥7,980** | [ear-a](https://jp.nothing.tech/products/ear-a) |
| **E-05** | Ear (open) | Nothing | オープンイヤー | 現行販売中 | ¥19,800 | 対象外 | [ear-open](https://jp.nothing.tech/products/ear-open) |
| **E-06** | CMF Clip Pro | CMF by Nothing | クリップ型オープンイヤー | 現行販売中 | ¥12,800 | 対象外 | [cmf-clip-pro](https://jp.nothing.tech/products/cmf-clip-pro) |
| **E-07** | CMF Buds Pro 2 | CMF by Nothing | 完全ワイヤレス | ホリデーセール中 | ¥9,800 | **¥7,800** | [cmf-buds-pro-2](https://jp.nothing.tech/products/cmf-buds-pro-2) |
| **E-08** | CMF Buds 2 | CMF by Nothing | 完全ワイヤレス | 現行販売中 | ¥7,800 | 対象外 | [cmf-buds-2](https://jp.nothing.tech/products/cmf-buds-2) |
| **E-09** | CMF Buds 2a | CMF by Nothing | 完全ワイヤレス | 現行販売中 | ¥6,000 | 対象外 | [cmf-buds-2a](https://jp.nothing.tech/products/cmf-buds-2a) |
| **S-01** | CMF Speaker M | CMF by Nothing | ポータブルスピーカー | ホリデーセール中 | ¥17,800 | **¥15,800** | [cmf-speaker-m](https://jp.nothing.tech/products/cmf-speaker-m) |
| **S-02** | CMF Speaker S | CMF by Nothing | ポータブルスピーカー | ホリデーセール中 | ¥9,800 | **¥8,800** | [cmf-speaker-s](https://jp.nothing.tech/products/cmf-speaker-s) |
| **W-01** | CMF Watch 3 Pro | CMF by Nothing | スマートウォッチ | ホリデーセール中 | ¥13,800 | **¥9,980** | [cmf-watch-3-pro](https://jp.nothing.tech/products/cmf-watch-3-pro) |
| **A-01** | CMF Headphone Pro Ear Cushions | CMF by Nothing | 交換用パーツ | 現行販売中 | ¥3,580 | 対象外 | [cmf-headphone-pro-ear-cushions](https://jp.nothing.tech/products/cmf-headphone-pro-ear-cushions) |
| **A-02** | CMF Phone 1 ケース | CMF by Nothing | モジュラーケース | 現行販売中 | ¥4,980 | 対象外 | [cmf-phone-1-case](https://jp.nothing.tech/products/cmf-phone-1-case) |
| **A-03** | CMF Phone 1 カードホルダー | CMF by Nothing | モジュラーアクセサリー | 現行販売中 | ¥2,980 | 対象外 | [cmf-phone-1-card-holder](https://jp.nothing.tech/products/cmf-phone-1-card-holder) |
| **A-04** | Phone (2) ガラスフィルム ※ | Nothing | 画面保護フィルム | 在庫切れ（サイトマップのみ） | ¥2,980 | 対象外 | [phone-2-screen-protector](https://jp.nothing.tech/products/phone-2-screen-protector) |
| **L-01** | ヘビーオンス パーカー | Nothing | アパレル | 現行販売中 | ¥15,800 | 対象外 | [nothing-hoodie](https://jp.nothing.tech/products/nothing-hoodie) |
| **L-02** | キャップ ※ | Nothing | アパレル | 在庫切れ（サイトマップのみ） | ¥6,000 | 対象外 | [nothing-cap](https://jp.nothing.tech/products/nothing-cap) |
| **L-03** | ラボコート ※ | Nothing | アパレル | 在庫切れ（サイトマップのみ） | ¥29,800 | 対象外 | [nothing-labcoat](https://jp.nothing.tech/products/nothing-labcoat) |

## 3. スマートフォン図鑑（現行ストア掲載 全7機種）

### 3.1 スマートフォン横断スペック比較表

| モデル | SoC | ディスプレイ | 背面カメラ / 前面 | Glyph / 外装防水 | バッテリー / 充電 | FeliCa / eSIM |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Phone (4a) Pro** | Snapdragon 7 Gen 4 | 6.83" AMOLED 144Hz / 5000nits | 50MP+50MP(3.5x望遠/140x)+超広角 / 32MP | 137 LED Matrix / IP65 | 5080mAh / 50W有線 | 対応 / 対応 |
| **Phone (4a)** | Snapdragon 7s Gen 4 | 6.78" AMOLED 120Hz / 4500nits | 50MP+50MP(3.5x望遠/70x)+超広角 / 32MP | 63 LED Bar / IP64 | 5080mAh / 50W有線 | 対応 / 対応(日本のみ) |
| **Phone (4b)** | Snapdragon 6 Gen 4 | 6.77" Super AMOLED 120Hz / 2000nits | 50MP+8MP超広角 / 16MP | 45 LED Bar / IP64 | 5200mAh / 33W有線 | 対応 / 対応(日本のみ) |
| **Phone (3)** | Snapdragon 8s Gen 4 | 6.67" AMOLED 120Hz / 4500nits | 50MP+50MP(3x望遠/60x)+50MP超広角 / 50MP | 489 Micro LED Matrix / IP68 | 5150mAh Si-C / 65W+15W無線 | 対応 / 対応 |
| **Phone (3a) Lite** | Dimensity 7300 Pro 5G | 6.77" AMOLED 120Hz / 3000nits | 50MP+8MP超広角+2MPマクロ / 16MP | Glyphライト / IP54 | 5000mAh / 33W有線 | 対応 / 対応(日本のみ) |
| **Phone (3a)** | Snapdragon 7s Gen 3 | 6.77" AMOLED 120Hz / 3000nits | 50MP+50MP(2x望遠/30x)+8MP超広角 / 32MP | Glyph Interface / IP64 | 5000mAh / 50W有線 | 対応 / 対応(日本のみ) |
| **Phone (2a)** | Dimensity 7200 Pro | 6.7" AMOLED 120Hz / 1300nits | 50MP+50MP超広角 / 32MP | 3ストリップ Glyph / IP54 | 5000mAh / 45W有線 | 対応 / 非対応 |

### [P-01] Nothing Phone (4a) Pro

* **公式URL**: [https://jp.nothing.tech/products/phone-4a-pro](https://jp.nothing.tech/products/phone-4a-pro)
* **公式画像アセット**: [Phone-4a-Pro-White.png](https://cdn.shopify.com/s/files/1/0582/6242/1665/files/Phone-4a-Pro-White.png?v=1772252234)
* **販売ステータス / GTIN**: 現行販売中（`InStock` / 2026年4月22日国内発売） / `6974434228252`
* **公式コピー**: 「世界初の140倍ウルトラズーム」「ソニー製センサー搭載トリプルカメラシステム」「Android 16対応Nothing OS」
* **価格・構成・カラー**: 国内公式ストア展開 `12GB + 256GB` **¥79,800** / カラー: **シルバー (Silver)**、**ブラック (Black)**、**ピンク (Pink)**
* **インダストリアルデザイン＆素材**: **100%再生アルミニウム製ユニボディバックカバー**（163.6 × 76.6 × 7.9 mm / 210 g）、背面 **137個ミニLED Glyphマトリックス**、Corning Gorilla Glass 7i、**IP65**、カーボンフットプリント **50.5 kg CO2e**。純正ケース＆100cm C-Cケーブル同梱。
* **主要仕様**: Snapdragon 7 Gen 4 / LPDDR5x / UFS 3.1 / 6.83" Flexible AMOLED（144 Hz、ピーク5000ニト） / 50MPメイン＋50MPペリスコープ望遠（光学3.5倍・最大140倍）＋超広角 / 前面32MP / 5080 mAh（50W有線） / eSIM・おサイフケータイ対応 / Nothing OS 5.0配信中。

### [P-02] Nothing Phone (4a)

* **公式URL**: [https://jp.nothing.tech/products/phone-4a](https://jp.nothing.tech/products/phone-4a)
* **公式画像アセット**: [Phone-4a-White.png](https://cdn.shopify.com/s/files/1/0582/6242/1665/files/Phone-4a-White.png?v=1772252232)
* **販売ステータス / GTIN**: 現行販売中（`InStock` / 2026年5月8日国内発売） / `6974434227736`
* **価格・構成・カラー**: `8GB + 128GB` **¥58,800** / `8GB + 256GB` **¥64,800** / カラー: **ホワイト**、**ブラック**、**ブルー**、**ピンク**
* **インダストリアルデザイン＆素材**: 背面 **63個ミニLED Glyphバー**（従来比輝度+40%）、163.9 × 77.5 × 8.5 mm / 205 g、Gorilla Glass 7i、**IP64**、51.13 kg CO2e。純正ケース同梱。
* **主要仕様**: Snapdragon 7s Gen 4 / 6.78" Flexible AMOLED（120 Hz、ピーク4500ニト） / 50MPメイン＋50MPペリスコープ望遠（光学3.5倍・最大70倍）＋超広角 / 前面32MP / 5080 mAh（50W有線） / eSIM・おサイフケータイ対応 / Nothing OS 5.0配信中。

### [P-03] Nothing Phone (4b)

* **公式URL**: [https://jp.nothing.tech/products/phone-4b](https://jp.nothing.tech/products/phone-4b)
* **公式画像アセット**: [product-thumbnail-white.webp](https://cdn.shopify.com/s/files/1/0582/6242/1665/files/product-thumbnail-white.webp?v=1783318773)
* **販売ステータス / GTIN**: 現行販売中（`InStock` / 2026年10月27日国内発売） / `6974434229297`
* **価格・構成・カラー**: `8GB + 128GB` **¥59,800** / カラー: 公式ストア **ホワイト**・**ブラック**（**ブルー**は楽天モバイル限定）
* **インダストリアルデザイン＆素材**: ポリウレタン高精度シースルーカメラバンプ＆樹脂ユニボディ、背面 **45個ミニLED Glyphバー**、側面 **Essential Key**、164.4 × 78.2 × 8.6 mm / 210 g、Dragontrail Pro Glass、**IP64**、54.7 kg CO2e。
* **主要仕様**: Snapdragon 6 Gen 4 / 6.77" Super AMOLED（120 Hz、ピーク2000ニト） / 50MPメイン＋8MP超広角 / 前面16MP（デュアルビュービデオ） / Nothing史上最大 **5200 mAh**（33W有線） / Bluetooth 6.0 / eSIM・おサイフケータイ対応 / Nothing OS 5.0は2027年1月中旬一般配信予定。

### [P-04] Nothing Phone (3)

* **公式URL**: [https://jp.nothing.tech/products/phone-3](https://jp.nothing.tech/products/phone-3)
* **公式画像アセット**: [Arbok-Primary-White.png](https://cdn.shopify.com/s/files/1/0582/6242/1665/files/Arbok-Primary-White.png?v=1750844237)
* **販売ステータス / GTIN**: 現行販売中・ホリデーセール対象（2025年8月28日国内発売） / `6974434225985`
* **価格・構成・カラー**: 通常 `12+256GB` **¥124,800** / `16+512GB` **¥139,800** → ホリデーセール **¥99,800〜** / **ホワイト**、**ブラック**
* **インダストリアルデザイン＆素材**: **489個 Micro LED Glyph Matrix**、160.60 × 75.59 × 8.99 mm / 218 g、Gorilla Glass 7i、**IP68 完全防水防塵**。
* **主要仕様**: Snapdragon 8s Gen 4 / 6.67" Flexible AMOLED（120 Hz、ピーク4500ニト） / 全4眼50MP（メイン＋3倍ペリスコープ60倍＋超広角＋前面50MP） / **Si/C 5150 mAh**（65W有線・15Wワイヤレス・5Wリバース無線） / Wi-Fi 7 / BT 6.0 / eSIM・おサイフケータイ対応 / OS 5年・セキュリティ7年保証（Nothing OS 5.0配信中）。

### [P-05] Nothing Phone (3a) Lite

* **公式URL**: [https://jp.nothing.tech/products/phone-3a-lite](https://jp.nothing.tech/products/phone-3a-lite)
* **販売ステータス / 価格 / カラー**: 現行販売中（2026年1月15日国内発売） / `8+128GB` **¥42,800**（microSD最大2TB対応） / **ホワイト**、**ブラック**
* **デザイン＆主要仕様**: 背面ガラス仕上げ、164 × 78 × 8.3 mm / 199 g、IP54 / Dimensity 7300 Pro 5G / 6.77" AMOLED 120Hz（3000ニト） / 50MP+8MP+2MP / 前面16MP / 5000 mAh（33W有線） / eSIM・おサイフケータイ対応 / Nothing OS 5.0配信対象。

### [P-06] Nothing Phone (3a)

* **公式URL**: [https://jp.nothing.tech/products/phone-3a](https://jp.nothing.tech/products/phone-3a)
* **販売ステータス / 価格 / カラー**: ホリデーセール対象・公式在庫切れ（`OutOfStock`） / 通常 ¥47,800〜 → **¥39,800〜** / **ホワイト**、**ブラック**
* **デザイン＆主要仕様**: 3ストリップGlyph＋Essential Key、163.5 × 77.5 × 8.35 mm / 208 g、IP64 / Snapdragon 7s Gen 3 / 6.77" AMOLED 120Hz / 50MP+50MP(2倍望遠)+8MP / 前面32MP / 5000 mAh（50W有線） / eSIM・おサイフケータイ対応。

### [P-07] Nothing Phone (2a)

* **公式URL**: [https://jp.nothing.tech/products/phone-2a](https://jp.nothing.tech/products/phone-2a)
* **販売ステータス / 価格 / カラー**: 現行販売中 / **¥55,800〜** / **ブラック**、**ミルク**
* **デザイン＆主要仕様**: 中央水平2眼「目」デザイン＋3ストリップGlyph、161.74 × 76.32 × 8.55 mm / 190 g、IP54 / Dimensity 7200 Pro / 6.7" AMOLED 120Hz / 50MP+50MP / 前面32MP / 5000 mAh（45W有線） / eSIM非対応・おサイフケータイ対応。

## 4. オーバーイヤーヘッドホン図鑑（現行ストア掲載 全4機種）

| モデル | ブランド | ドライバー / 監修 | ANC | 再生（ANCオフ/オン） | 物理操作子 / 重量・防水 | 価格（税込） | URL |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| **Headphone (1) Pro** | Nothing | 40mm+13×8mm+**xMEMS** 3基 / Metropolis Studios | 46 dB (10マイク) | 68h / 30h | Roller+Paddle+Flat EQスイッチ / 327g・IP52 | ¥64,800 | [headphone-1-pro](https://jp.nothing.tech/products/headphone-1-pro) |
| **Headphone (1)** | Nothing | 40mmカスタム / **KEF** | 42 dB (6マイク) | 80h / 35h | Roller+Paddle+専用ボタン / 329g・IP52 | ¥39,800 | [headphone-1](https://jp.nothing.tech/products/headphone-1) |
| **Headphone (a)** | Nothing | 40mmチタンコート | 40 dB | **135h** / 72〜75h | Roller+Paddle / 310g・IP52 | ¥19,800（通常¥27,800） | [headphone-a](https://jp.nothing.tech/products/headphone-a) |
| **CMF Headphone Pro** | CMF | 40mmニッケルメッキ / Audiodo | 40 dB (5マイク) | **100h** / 50h | **Energy Slider**+Roller+交換クッション / 283g・IPX2 | ¥15,800 | [cmf-headphone-pro](https://jp.nothing.tech/products/cmf-headphone-pro) |

## 5. イヤホン＆オープンイヤー図鑑（現行ストア掲載 全9機種）

| モデル | ブランド / 形式 | ドライバー / 独自機構 | ANC | 再生（単体/ケース込） | コーデック / BT | 価格（税込） | URL |
| :--- | :--- | :--- | :--- | :--- | :--- | ---: | :--- |
| **Ear (3)** | Nothing / カナル | 12mm / **ケース内蔵Super Mic (`TALK`)** | 45 dB + 顎骨VPU | 10h / 38h (Qi対応) | LDAC / BT 5.4 | ¥25,800 | [ear-3](https://jp.nothing.tech/products/ear-3) |
| **Ear (3a)** | Nothing / カナル | 12mm / **32MB内蔵録音 (`Audio Snapshot`)** | 45 dB | 10h / 42h | LDAC / BT 6.0 | ¥13,800（通常¥15,800） | [ear-3a](https://jp.nothing.tech/products/ear-3a) |
| **Ear** (2024) | Nothing / カナル | **11mmセラミック振動板** | 45 dB | 8.5h / 40.5h (Qi対応) | **LDAC & LHDC 5.0** / BT 5.3 | ¥19,800 | [ear](https://jp.nothing.tech/products/ear) |
| **Ear (a)** | Nothing / カナル | 11mm PMI+TPU / バブル型ケース | 45 dB | 9.5h / 42.5h | LDAC / BT 5.3 | ¥7,980（通常¥12,800） | [ear-a](https://jp.nothing.tech/products/ear-a) |
| **Ear (open)** | Nothing / 開放フック | **14.2mmチタンコート段階型** | 非搭載 | 8h / 30h | SBC, AAC / BT 5.3 | ¥19,800 | [ear-open](https://jp.nothing.tech/products/ear-open) |
| **CMF Clip Pro** | CMF / 開放クリップ | 10.8mm / **ケースSmart Dial** + 物理ボタン | 非搭載 | 10h / 32.5h | **LDAC**対応 | ¥12,800 | [cmf-clip-pro](https://jp.nothing.tech/products/cmf-clip-pro) |
| **CMF Buds Pro 2** | CMF / カナル | **11mm+6mm平面ツイーター** / **Smart Dial** | **50 dB** | 11h / 43h | LDAC / BT 5.3 | ¥7,800（通常¥9,800） | [cmf-buds-pro-2](https://jp.nothing.tech/products/cmf-buds-pro-2) |
| **CMF Buds 2** | CMF / カナル | 11mm PMI + Dirac Opteo / Smart Dial | 48 dB | **13.5h / 55h** | SBC, AAC / BT 5.4 | ¥7,800 | [cmf-buds-2](https://jp.nothing.tech/products/cmf-buds-2) |
| **CMF Buds 2a** | CMF / カナル | 12.4mmバイオファイバー + Dirac | 42 dB | 8h / 35.5h | SBC, AAC | ¥6,000 | [cmf-buds-2a](https://jp.nothing.tech/products/cmf-buds-2a) |

## 6. ポータブルスピーカー図鑑（現行ストア掲載 全2機種）

* **[S-01] CMF Speaker M**（[cmf-speaker-m](https://jp.nothing.tech/products/cmf-speaker-m)）: 通常 ¥17,800 → **セール ¥15,800** / Orange, Turquoise, Dark Grey, White / 牛乳パック造形＋キャリーハンドル＋交換パネル＋**DIY 3Dプリント対応ノブ**、602 g、**IP68**、35 W RMS（Ø70mmウーファー25W＋Ø16mmツイーター10W）、最大18時間、BT 6.0、Auracast、USB-Cロスレス。
* **[S-02] CMF Speaker S**（[cmf-speaker-s](https://jp.nothing.tech/products/cmf-speaker-s)）: 通常 ¥9,800 → **セール ¥8,800** / Turquoise, Dark Grey, White, Orange / カラビナ一体型牛乳パック造形＋交換パネル＋DIY 3Dプリント対応ノブ、334 g、**IP68**、10 W RMS（Ø45mm＋デュアルパッシブラジエーター）、最大18時間、BT 6.0、Auracast、USB-Cロスレス。

## 7. スマートウォッチ図鑑（現行ストア掲載 全1機種）

* **[W-01] CMF Watch 3 Pro**（[cmf-watch-3-pro](https://jp.nothing.tech/products/cmf-watch-3-pro)）: 通常 ¥13,800 → **セール ¥9,980** / Orange, Light Green, Light Grey, Dark Grey / 1.43" AMOLED（466×466、60FPS、最大670ニト）、**デュアルバンドGPS（L1+L5）**、**IP68**、350 mAh（通常13日間／省電力60日間）、録音音声書き起こし、131スポーツモード、51.0〜52.4 g。

## 8. 純正アクセサリー＆アパレル図鑑（現行・サイトマップ掲載 全7製品）

* **[A-01] CMF Headphone Pro Ear Cushions**（[cmf-headphone-pro-ear-cushions](https://jp.nothing.tech/products/cmf-headphone-pro-ear-cushions)）: **¥3,580** / ライトグリーン、オレンジ / ヴィーガンレザー、45 g、ツイスト交換式。
* **[A-02] CMF Phone 1 ケース**（[cmf-phone-1-case](https://jp.nothing.tech/products/cmf-phone-1-case)）: **¥4,980** / ブルー、ライトグリーン / ヴィーガンレザー交換バックカバー＋取り外しツール同梱。
* **[A-03] CMF Phone 1 カードホルダー**（[cmf-phone-1-card-holder](https://jp.nothing.tech/products/cmf-phone-1-card-holder)）: **¥2,980** / オレンジ / マグネット装着式・最大3枚収納・タッチ決済対応。
* **[A-04] Phone (2) ガラスフィルム**（[phone-2-screen-protector](https://jp.nothing.tech/products/phone-2-screen-protector)）: **¥2,980** / 在庫切れ（サイトマップのみ）。
* **[L-01] ヘビーオンス パーカー (Nothing Hoodie)**（[nothing-hoodie](https://jp.nothing.tech/products/nothing-hoodie)）: **¥15,800** / ダークブルー / S〜XL / 550 gsm GOTS認証100%オーガニックコットン。
* **[L-02] キャップ (Nothing Transparent Cap)**（[nothing-cap](https://jp.nothing.tech/products/nothing-cap)）: **¥6,000** / ホワイト（半透明） / 在庫切れ / 56 gsm GRS認証100%ナイロン透明リップストップ。
* **[L-03] ラボコート (Nothing Transparent Labcoat)**（[nothing-labcoat](https://jp.nothing.tech/products/nothing-labcoat)）: **¥29,800** / ホワイト（半透明） / 在庫切れ / 1970年代IBM工場着想、56 gsm GRS認証透明リップストップ、YKK Natulon再生ファスナー。

## 9. 公式サポート・OS対象表・外部チャネル・歴代アーカイブ（全34製品）

### 9.1 最新グローバル発表・国内ECチャネル展開モデル（4製品）
* **[X-01] Nothing Ear (note)** — 2026年12月発表（US \$199 / UK £179、日本価格未発表）。削り出しアルミカセット型ケース＋Super Mics＋物理 `RECORD`/`TALK` ボタン＋512 MBオフライン録音メモリ、11mm+4mm BAハイブリッド、BT 6.1、Essentialアプリ（MCP＆Granola連携）。
* **[X-02] CMF Buds Neo** — **¥3,800**（2026年10月12日 国内Amazon・楽天公式等発売）。装飾用回転ダイヤルリング、12.4mm、35dB ANC、最大52時間、BT 6.0。
* **[X-03] CMF Phone 2 Pro** — **¥42,800〜¥47,800**（2025年7月24日国内発売）。7.8mm薄型、Dimensity 7300 Pro、50MP 3眼、FeliCa＆eSIM完全対応、Nothing OS 5.0対象（2027年1月中旬予定）。
* **[X-04] Nothing Phone (3a) Pro** — 2025年3月グローバル発表。Snapdragon 7s Gen 3、円形アイランド50MPペリスコープ望遠、Nothing OS 5.0対象。

### 9.2 歴代レガシースマートフォン＆限定版（5製品）
* **[AR-P1] Nothing Phone (1)**（2022/08/19、¥63,800〜、Snapdragon 778G+、初代Glyph約900 LED、EOL）
* **[AR-P2] Nothing Phone (2)**（2023/07/25、¥79,800〜、Snapdragon 8+ Gen 1、33ゾーンGlyph、EOL）
* **[AR-P3] Nothing Phone (2a) Plus**（Dimensity 7350 Pro、前面50MP、Nothing OS 5.0対象）
* **[AR-P4] Phone (2a) Special / Community Edition**（3原色特別版 / 蓄光グリーン背面Community版）
* **[AR-P5] CMF Phone 1**（2024/07、¥44,800、Dimensity 7300、ステンレスネジ＆Accessory Point、EOL）

### 9.3 歴代オーディオ＆ウェアラブル（9製品）
* **[AR-A1] Nothing Ear (1)**（2021年創業第1号、Teenage Engineering共同設計）
* **[AR-A2] Nothing Ear (stick)**（2022年、リップスティック回転クリアケース）
* **[AR-A3] Nothing Ear (2)**（2023/03/30、¥22,800、LHDC 5.0、ピンチ操作）
* **[AR-A4] CMF Buds Pro** / **[AR-A5] CMF Buds** / **[AR-A6] CMF Neckband Pro**（3-in-1 Smart Dial初搭載） / **[AR-A7] CMF Buds 2 Plus**
* **[AR-W1] CMF Watch Pro**（スクエア1.96" AMOLED） / **[AR-W2] CMF Watch Pro 2**（2024/07/12、¥11,000、交換ベゼル＆回転クラウン）

### 9.4 公式サポート登録済 充電器・ケーブル・旧ケース・コラボ（16製品）
`Power (45 W)` / `CMF Power 65W GaN` / `CMF Power 33W faster` / `充電ケーブル (c-c) 100cm` / `充電ケーブル (c-c) 180cm` / `Phone(1) USB(C-C) cable` / `Phone(2) USB(C-C) cable` / `Phone (2a) USB(C-C) cable` / `CMF Phone 1 Cable` / `Phone (1) ケース` / `Phone (1) ガラスフィルム` / `Phone (2) ケース` / `Phone (2a) ケース` / `Phone (2a) ガラスフィルム` / `CMF Phone 1 Screen Protector` / `Casetify Mini Pouch`
