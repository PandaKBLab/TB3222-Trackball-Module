# TB3222 トラックボールモジュール

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [Deutsch](docs/languages/README.de.md) · [Français](docs/languages/README.fr.md) · [Español](docs/languages/README.es.md) · [Português (Brasil)](docs/languages/README.pt-BR.md) · [한국어](docs/languages/README.ko.md) · [Italiano](docs/languages/README.it.md) · [Русский](docs/languages/README.ru.md) · [Polski](docs/languages/README.pl.md)

ZMK キーボードへの組み込み向けトラックボールセンサーモジュールです。搭載センサーの正確な型番は **PixArt PAW3222LU-TJDU** です。

本リポジトリでは完成品モジュールの使用資料、Zephyr/ZMK ドライバー、ホスト基板用フットプリントを提供します。内部回路図、配線、製造用 PCB データ、Gerber、内部部品表は公開対象に含まれません。

![モジュールの外形とインターフェース寸法](docs/images/TB3222-interface.svg)

| 項目 | 仕様 |
| --- | --- |
| 基板外形 | 17 × 17 mm、角 R1 |
| PCB 板厚 | **1.0 mm**。実装部品やレンズを含む全高ではありません |
| 電源 / 信号電圧 | **3.3 V / 3.3 V**。5 V を接続しないでください |
| 外部信号 | VCC、GND、SCLK、MOTION、NCS、SDIO |
| 通信 | SCLK、双方向 1 線 SDIO、負論理 NCS。MOTION は負論理の動作割り込み出力 |
| 固定穴 | **M1.4 ねじ**用 Ø1.5 mm 通し穴 × 4、中心間隔 11 × 11 mm |
| 接続方法 | キャスタレーション（半穴）、6 極 / 0.5 mm FPC、半穴へのリード線はんだ付け |
| レンズ取付穴 | **PAW3222LU-TJDU の純正組み合わせレンズ**の穴配置 |

ボール径、レンズの具体的な品番、光学動作高さ、ブラケット寸法は未確定です。PCB の取付寸法だけではトラックボール全体の機構は決まりません。

## ピン配置

**センサー面から見て、FPC コネクターを下側**に置きます。この向きで FPC 信号パッドは **左から 1～6** です。

| ピン | 信号 | TB3222 から見た方向 |
| --- | --- | --- |
| 1 | SDIO | 双方向データ |
| 2 | NCS | 入力、負論理 |
| 3 | MOTION | 出力、負論理 |
| 4 | SCLK | クロック入力 |
| 5 | GND | グラウンド |
| 6 | VCC | 3.3 V 電源 |

左右両側の半穴は上から **VCC → GND → SCLK → MOTION → NCS → SDIO**、ピッチは 2.54 mm です。同じ信号の左右パッドには同じ論理番号を割り当てています。裏面から見ると左右が反転します。

FPC は下接点・フリップロック式、対応ケーブル厚は 0.3 mm です。補強板の色だけで配線を判断せず、接点方向と両端の導通を確認してください。着脱は電源を切って行います。

## 取付方法

- **M1.4 ねじ固定：** 四隅の Ø1.5 mm 穴を使用し、スペーサーなどで支持します。穴はねじ切りされていません。ねじ長は機構に合わせて選定してください。
- **FPC 接続：** モジュールは別途固定し、ロック操作とケーブルの曲げに必要な空間を確保します。ケーブルにモジュールやボールの荷重を掛けないでください。
- **半穴のはんだ付け：** 下記フットプリントを使用し、向き、裏面の逃げ、はんだ付け条件を確認します。ペースト層があることは実装済みモジュールの再リフロー適合を保証しません。
- **リード線接続：** 試作に使用できます。別途固定し、配線にストレインリリーフを設けてください。

**A 版**は中央の基材を残し、レンズ位置決めピン用の長穴を 3 個設けます。**B / LensSlot 版**はレンズ、上側の受動部品領域、下側の FPC コネクターを一つの貫通開口で逃がします。加工対象はホスト基板で、モジュール自体の PCB は変更しません。突出量、組立高さ、FPC ロックとケーブルの空間は実物で確認してください。

## シンボル・デバイス・ホスト基板用フットプリント

[EasyEDA 完全デバイスライブラリー](hardware/easyeda/TB3222_Module_Library.elibz2)には、**デバイス 4 個、シンボル 2 個、関連付け済みフットプリント 4 個**が含まれます。インポート後、デバイスのローカルライブラリーで **TB3222** を検索してください。[KiCad シンボルライブラリー](hardware/kicad/TB3222.kicad_sym)も提供します。KiCad のフットプリントライブラリー名は **TB3222** にしてください。

**1 番ピンは 1.8 × 1.8 mm の正方形、2～6 番ピンは 2.2 × 1.6 mm の長円形**です。位置と番号は変更していません。**A 版**は元の 3 穴中心に **2.0 × 2.4 mm × 2 個、2.5 × 2.9 mm × 1 個**の縦長穴を配置し、中央基材を残します。9.10 × 7.50 mm の位置表示シルクは長穴を避けます。**B / LensSlot 版**は中央 **9.50 × 7.90 mm**、上側 **6.0 × 3.0 mm**、FPC 部 **6.0 × 5.0 mm** を連結した貫通開口で、曲がり部は **R0.5** です。FPC の開口はモジュール下端の投影から **0.4 mm** 外側へ延びます。シルクは開口の外側です。

![A / B ホスト基板開口](docs/images/TB3222-AB-clearance.svg)

M1.4/FPC 専用版は**電気パッドを持たない機械部品デバイス**です。FPC コネクターは別途配線してください。存在しない 6 ピンの PCB 接続は作成しません。座標はセンサー面から見た向きです。裏返して取り付ける場合は、偏心した光学開口を含めデバイス全体を鏡像にしてください。

![CAD バリエーション](docs/images/TB3222-cad-variants.svg)


| 取付方法 | KiCad | 嘉立创EDA / EasyEDA プロフェッショナル版 |
| --- | --- | --- |
| 半穴 | [Castellated](hardware/kicad/TB3222.pretty/TB3222_Castellated_17x17mm.kicad_mod) | [Castellated](hardware/easyeda/TB3222_Castellated_17x17mm.efoo) |
| 半穴 + M1.4 | [Castellated + M1.4](hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_17x17mm.kicad_mod) | [Castellated + M1.4](hardware/easyeda/TB3222_Castellated_M1p4_17x17mm.efoo) |
| M1.4、別途 FPC / 配線接続 | [M1.4](hardware/kicad/TB3222.pretty/TB3222_M1p4_17x17mm.kicad_mod) | [M1.4](hardware/easyeda/TB3222_M1p4_17x17mm.efoo) |
| 半穴 + M1.4 + レンズ開口 | [LensSlot](hardware/kicad/TB3222.pretty/TB3222_Castellated_M1p4_LensSlot_17x17mm.kicad_mod) | [LensSlot](hardware/easyeda/TB3222_Castellated_M1p4_LensSlot_17x17mm.efoo) |

原点はモジュール外形の中心、1 番ランドは正方形 1.8 × 1.8 mm、残りは長円形 2.2 × 1.6 mm です。ホスト基板の推奨固定穴は Ø1.6 mm NPTH、モジュール自体の穴は Ø1.5 mm です。内部回路は含まれません。

KiCad では `hardware/kicad/TB3222.pretty` をフットプリントライブラリーに追加します。EasyEDA ではネイティブ `.efoo` をプロフェッショナル版のフットプリントファイルとして取り込み、ライブラリーに保存してください。[導入方法](docs/languages/GUIDE.ja.md)を参照してください。

## ZMK ドライバー

資料とドライバーは本リポジトリで管理します。`zephyr/module.yml` のモジュール名は `zmk-driver-tb3222`、デバイスツリーの compatible は `pixart,paw3222` です。搭載型番は **PAW3222LU-TJDU** です。

キーボード設定の west 依存関係に本リポジトリを追加し、確認済みコミットを固定してください。SPI、GPIO、input、ZMK pointing を有効にしてから `CONFIG_PAW3222` を有効にします。バス、SDIO の双方向処理、MOTION GPIO、input listener は実機の設計に合わせる必要があります。分割キーボードの子機側にセンサーを接続する場合は入力イベントの転送も必要です。

**現時点ではキーボード用サンプルコード、GPIO のサンプル割り当て、サンプルファームウェアは公開しません。** 実機で動作確認できた設定のみ後日追加します。ドライバーは上流コードを整理した段階で、TB3222 を搭載した対象キーボードでの検証待ちです。追従動作、軸方向、スリープ、消費電力は未検証です。

## 詳細資料

[日本語の技術ガイド](docs/languages/GUIDE.ja.md)では、インターフェース、寸法と取り付け、KiCad / EasyEDA ライブラリーの導入、A/B 開口、ZMK 設定、ドライバーの出典と検証状況を説明します。

## ライセンス

ソフトウェア、独自の文書、シンボル、デバイス、外部モジュール用フットプリントは [Apache-2.0](LICENSE) で提供します。第三者の著作権表示は [NOTICE](NOTICE) を参照してください。非公開の内部ハードウェア設計資料は対象外です。
