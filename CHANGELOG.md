# 変更履歴 / Changelog

0.2.0 以降の変更を記録します。0.2.0 は最初の公開版です。

## 0.10.2 (2026-12-26)

`RUNGIEC_VERSION` は 1002 です。マクロ（`rungiec.iec`、`rungiec_st.iec`、`rungiec_ld.iec`）は、バージョンの 4 個の define のほかは 0.10.1 から変わりません。全テストが通ることを、jiepp 1.8.0 を同梱する Jiecc 9.14.0 と、jiepp 1.10.0 を同梱する Jiecc 9.16.0 で確認しました。

**Jiecc 9.16.0 に移る前に**: ラダーのプログラムで `en` / `eno`（大文字小文字は区別しません）という名前の変数を宣言している場合は、名前を変えてください。Jiecc 9.16.0 は、`en` / `eno` を POU の EN 入力と ENO 出力の名前としてだけ受け付けるので、ほかの用途の変数はエラーになります。

### テスト / Tests

- `t098` の BOOL の変数 `En` を `X` に改めました（上の理由）。
- CI が取得する Jiecc の版を 9.16.0 にしました。

### 文書 / Documentation

- 確認した版に、jiepp 1.10.0 を同梱する Jiecc 9.16.0 を加えました（README・AGENTS.md・`docs/DESIGN.md`）。
- `docs/REFERENCE.md` の `ST_EXEC` の例の変数 `En` を `X` に改めました。

## 0.10.1 (2026-12-19)

`RUNGIEC_VERSION` は 1001 です。マクロ（`rungiec.iec`、`rungiec_st.iec`、`rungiec_ld.iec`）は、バージョンの 4 個の define のほかは 0.10.0 から変わりません。全テストが通ることを、jiepp 1.6.1 を同梱する Jiecc 9.12.0 と、jiepp 1.8.0 を同梱する Jiecc 9.14.0 でも確認しました。

### ツール / Tools

- `tools/run_tests.py` は、テストの `(* @expect 種別 *)` の種別（`pass` / `pp-error` / `run-error` / `residual`）を、jiepp を実行する前に確かめます。綴りの誤りは `unknown @expect kind` の失敗になります（これまでは jiepp や jiecc を実行した後で判定し、別の失敗の理由に隠れることがありました）。
- 例題の LD モードの変換で `-t omron` が失敗したとき、`tools/run_tests.py` は失敗をその 1 件だけに数え、ほかの 3 ターゲットの本文の比較は `NOT COMPARED`、往復の検査は `NOT RUN` の行にします（これまでは同じ原因で失敗を 5 件数えていました）。
- `tools/gen_arity_table.py --check` は、表の範囲の外に書いた表の名前の define（`_RUNGIEC_SERIES_33`、`_RUNGIEC_IS_NODE_650` など）も失敗にします。`--check` / `--nodes` / `--ld` を組み合わせたときと、その 3 つに 32 以外の `--max` を付けたときは、引数の誤り（終了コード 2）にします（これまでは片方を黙って無視していました）。
- `tools/ld_xml_roundtrip.py` の `--xsd` を省けるようにしました。省くと、テストランナーと同じく環境変数 `RUNGIEC_IEC10_XSD`、無ければ `tools/IEC61131_10_Ed1_0.xsd` を使い、どちらも無ければ XSD の検査を `NOT RUN`（終了コード 3）にします。`--xsd` か `RUNGIEC_IEC10_XSD` のパスがファイルでなければ終了コード 2 です。
- `tools/xml2rungiec.py` は、ラングの変換中の例外（変換器の不具合）を、例外の名前とメッセージだけでなくトレースバックごと出力と `xml2rungiec.json` に残します。

### テスト / Tests

- `t030` の利用者の関数 `Add` を `AddInts` に改めました。jiecc が標準の汎用関数 `add` を定義するようになり、`jiecc --run` では標準の POU と同じ名前の POU が `DUPLICATE_SYMBOL` になるためです。
- テストの枠組み jiecunit（git submodule の `vendor/jiecunit`）を v9.0.0 にしました。v8.4.0 のままでも、Jiecc 9.14.0 で全テストが通ります。
- CI は、版を固定した Jiecc 9.12.0 のアーカイブ（`histories/jiecc.9.12.0.zip`・`.tgz`）を取得し、SHA-256 を確かめてから使います。
- `f005` と `f024` のラダー図のコメントを、直後のマクロに合わせました（`f005` は並列の枝 `B`、`f024` は `RUNG` の中に書いた `LABEL(Skip)`）。Git で追跡する `f005` と `f024` の展開後の ST はコメントの分だけ変わり、`f005` の実行ログはエラーの行番号が変わりました。

### 文書 / Documentation

- 確認した版に Jiecc 9.12.0 と、jiepp 1.8.0 を同梱する Jiecc 9.14.0 を加えました（README・AGENTS.md・`docs/DESIGN.md`）。
- AGENTS.md の「図の書き方」に、誤りを試すテストで `RUNG` などの子に書いた `LABEL(L)` の記法 `--<L:>--` を加えました。
- テストの番号は種類ごとの通し番号で、消したテストの番号は使い直さないことと、今の欠番を `docs/TESTING.md`・`docs/DESIGN.md`・AGENTS.md に書きました。
- `docs/DESIGN.md` の lint の規則 LN4 の説明に、検査している `xor` を加え、LD モードでもエッジのスロットの上限 `RUNGIEC_EDGE_MAX` を検査する理由を書きました。
- LD モードでは、ネットワークの間に書いた利用者の ST の文が、Jiecc 9.12.0 まではエラーにならずに LD の本文の XML に文字のまま残り、Jiecc 9.14.0 では `INVALID_SYNTAX` で止まることを、`docs/GUIDE.md` の「LD モードの制約」と `docs/REFERENCE.md` の「上限とエラー」に書きました。
- `docs/GUIDE.md` と `docs/REFERENCE.md` の例の利用者の関数 `Add` を `AddInts` に改めました（`t030` と同じ理由）。
- 1 つのファイルのネットワークが多いときの jiepp の上限（PP64）と、超えるおよその本数、対処を `docs/REFERENCE.md` の「上限とエラー」に書きました。
- `tools/ld_xml` の変換器の入力を、形式（IEC 61131-10 の LD XML。標準の形と Omron の拡張の形）で説明するようにしました。

## 0.10.0 (2026-12-06)

`RUNGIEC_VERSION` は 1000 です。マクロ（`rungiec.iec` などを include して使うとき）に必要なツールは jiepp 1.4.0 と Jiecc 9.4.0 のままです。テストの実行には Jiecc 9.8.0 以上が必要になりました（下の「テスト」）。全テストが通ることを、jiepp 1.6.0 を同梱する Jiecc 9.8.0 と、jiepp 1.6.1 を同梱する Jiecc 9.10.0 で確認しました。Jiecc 9.4.0（jiepp 1.4.0）では、t / x 以外のテストと例題の変換が通ることを確認しました。

### テスト / Tests

- Jiecc 9.10.0（jiepp 1.6.1）でテストが通るようにしました。Jiecc 9.10.0 では、0.8.0 のテストのうち 130 件が失敗していました。
- テストの枠組み jiecunit（git submodule の `vendor/jiecunit`）を v8.4.0 にしました。jiecunit v8.2.0 以前は、Jiecc 9.10.0 の `jiecc --run` で `bool_to_string` が `DUPLICATE_SYMBOL` になり、t / x のテストを実行できません。
- タイマのテストは、jiecc の組み込みの `TON` / `TOF` / `TP` を使うようにしました。Jiecc 9.10.0 は、テストが定義していた代用の `TON` を `DUPLICATE_SYMBOL` にします。ランナー `tools/run_tests.py` は t / x のテストを `jiecc --run --cycle-time 100ms`（Jiecc 9.8.0 で加わった仮想クロック）で実行するので、タイマは 1 スキャンに 100 ms 進み、結果は実行速度に左右されません。1 スキャンの時間は、テストのヘッダ `(* @cycle-time 250ms *)` で変えられます（t / x だけ。これまでの `{#define T_STDFB_STEP ...}` の代わり。`t057`、`x_on_delay_timer`、`x_automatic_door`、`x_traffic_light` が使います）。`tests/support/t_stdfb.iec` には、IEC に無い積算タイマ `TONR` の代用品だけを残しました。
- ランナーが求める jiecc の版を Jiecc 9.8.0 以上にしました（`MIN_JIECC`。jiepp は 1.4.0 以上のまま）。
- Git で追跡する `tests/expanded` の出力は、`f020`・`f025`・`f026` の 3 件で、代用品の include を外した分だけ展開後の ST が短くなり、`.run.txt` の行番号が変わりました。ほかの出力は Jiecc 9.10.0（jiepp 1.6.1）でも変わりません。

### 文書 / Documentation

- jiecunit v8.4.0、テストに必要な Jiecc 9.8.0、確認した版、`@cycle-time` とタイマの扱いを README・AGENTS.md・CONTRIBUTING.md・`docs/DESIGN.md`・`docs/TESTING.md` に書きました。`docs/REFERENCE.md` のバージョンの表を 0.10.0 にしました。

## 0.8.0 (2026-11-28)

`RUNGIEC_VERSION` は 800 です。必要なツールは jiepp 1.4.0 と Jiecc 9.4.0 のままで、Jiecc 9.4.0・9.6.0 と、jiepp 1.6.0 を同梱する Jiecc 9.8.0 で全テストが通ることを確認しました。

### 変更 / Changes

- 名前の表記を、すべて大文字の `RUNGIEC` から `Rungiec` に改めました。文書・コメントのほか、利用者に見える出力も変わります。`rungiec.iec` などの `{#error}` と `__assert` の PP91 のメッセージ（`Rungiec needs Jiecc 9.4.0 or later`、`Rungiec SERIES has 0 elements, allowed 1 to 16`、`Rungiec LD: nesting exceeds 16` など）と、`tools/` のスクリプトの出力です。PP91 のメッセージを文字列で照合していた場合は、照合の文字列を直してください。マクロの名前（`BEGIN_RUNGIEC`・`END_RUNGIEC`・`RUNGIEC_VAR`・`RUNGIEC_NEST_MAX`・`RUNGIEC_VERSION` など）は変わりません。この変更履歴の、これまでの版の記述も `Rungiec` に改めました。
- lint の規則 LN8 は、`__assert` と `{#error}` のメッセージが `Rungiec ` で始まることを確かめます（これまでは `RUNGIEC `）。

### テスト / Tests

- テストの枠組み jiecunit（git submodule の `vendor/jiecunit`）を v8.2.0 にしました。jiecunit v8.2.0 にも Jiecc 9.4.0 が必要です。
- Git で追跡する `tests/expanded` の出力を、Jiecc 9.8.0（jiepp 1.6.0）のものにしました。jiepp 1.6.0 は、include したファイルの中の診断の前に `In file included from <ファイル>:<行>:` の行を出すので、`e009` などの 14 個の `.pp.txt` に、この行が加わりました。jiepp 1.4.0 で実行すると、この 14 個がこの行の分だけ変わります（テストの合否は変わりません）。

### 文書 / Documentation

- 確認した版（jiepp 1.4.0・1.6.0、Jiecc 9.4.0・9.6.0・9.8.0）を README・AGENTS.md・`docs/DESIGN.md` に、jiecunit v8.2.0 を README・AGENTS.md・CONTRIBUTING.md・`docs/DESIGN.md`・`docs/TESTING.md` に書きました。`docs/REFERENCE.md` のバージョンの表を 0.8.0 にしました。

## 0.6.0 (2026-11-15)

`RUNGIEC_VERSION` は 600 です。必要なツールは jiepp 1.4.0 と Jiecc 9.4.0 のままで、Jiecc 9.4.0 と 9.6.0 で全テストが通ることを確認しました。

### 不具合の修正 / Fixes

- `rungiec.iec` の Jiecc の版の検査を、論理演算子を使わない `{#ifndef _JIECC_FULL_VER}` / `{#elif _JIECC_FULL_VER < 90400}` の形にしました。0.4.0 の検査は `&&` を使っていたので、前処理が jiepp 1.2.0 の Jiecc 9.2.0 では PP91 `Rungiec needs Jiecc 9.4.0 or later` が出ず、条件式の PP51 / PP52 だけになっていました。今は Jiecc 9.2.0 でも PP91 が出ます（PP51 / PP52 も並びます）。公開マクロは変わりません。

### ツール / Tools

- `tools/run_tests.py` は、jiecunit v8.0.0 が時計の無い `jiecc --run` で所要時間の代わりに出す `(n/a)` を、`(0us)` と同じく取り除いてから結果の行を照合します。
- `tools/run_tests.py --only` が何のテストにも一致しないとき、終了コード 2 にしました（0 件の成功に見えていました）。
- `tools/run_tests.py` は起動時に jiepp と jiecc の版を確かめ、jiepp 1.4.0 / Jiecc 9.4.0 より古いか版が読めなければ、テストを始めずに終了コード 2 で終わります（古いツールでは全テストが個別に失敗していました）。
- `tools/run_tests.py` はテストを同時に 2 本まで実行します（`--jobs 1` で 1 本ずつ）。結果の行は今までどおり名前の順に出ます。全体の時間は、開発機で 640 秒から 400 秒になりました。
- XSD の検査（環境変数 `RUNGIEC_IEC10_XSD`）は、XSD を 1 回だけ読みます。
- XSD の検査は、環境変数 `RUNGIEC_IEC10_XSD` が無いとき `tools/IEC61131_10_Ed1_0.xsd` を使います（テストランナーと `tools/ld_xml` の単体テスト）。XSD（PLCopen の配布物）と lxml の入手の手順を README の「ツールの入手」に書きました。XSD は Git で追跡しません。
- 例題の変換の検査で、jiecc の出力を `error:` / `warning:` の形の診断の行だけで判定するようにしました。今までは出力のどこかに error か warning の語があれば失敗にしたので、`examples/error_latch.iec` のようなパスが出ただけで失敗になりました。
- `tools/gen_arity_table.py --check` に 32 以外の `--max` を付けると、引数の誤り（終了コード 2）にしました。今までは表の一部だけを比べて OK と出していました。
- 内部の整理（動作と出力は変わりません）: `tools/ld_xml` の変換器とツールで重複していた定数と関数（`NS`、`MC_MAX`、`safe_name`、`write_text`）を `tools/ld_xml/common.py` にまとめ、書くだけで読まれていない欄を消しました。`rungiec_ld.iec` の `_RUNGIEC_LD_RUNG_I` は、Rung の始まりを `_RUNGIEC_LD_HEAD` で書きます。

### テスト / Tests

- テストの枠組み jiecunit（git submodule の `vendor/jiecunit`）を v8.0.0 にしました。jiecunit v8.0.0 にも Jiecc 9.4.0 が必要です。
- タイマの代用品 `tests/support/t_stdfb.iec` は、1 回の呼び出しで進む時間を、include の前の `{#define T_STDFB_STEP ...}` で変えられるようにしました（定義しなければ今までどおり 100 ms）。経過時間を 4 s までの表で数えるのをやめたので、4 s を超える PT も満了します（24 h で数えるのを止めます）。PT が 4 s 以下のときの動作は変わりません。自分で `TON` を定義していた `t057`、`x_on_delay_timer`、`x_automatic_door`、`x_traffic_light` は、この代用品を使うようにしました。`t057` と `x_on_delay_timer` は、`IN` が立ち上がったスキャンを ET = 0 と数えるので、期待の表を作り直しました（PT = T#1s は 250 ms 刻みで 5 スキャン目に満了します）。
- `e002_series_17_terms` は `RUNG` の 17 項を試していたので、名前を `e002_rung_17_terms` に変えました。`SERIES` の 17 項は新しい `e074_series_17_terms` で試します。
- ほかのテストと同じことしか確かめていなかった `t016_shared_contact_two_coils`（`t011` に含まれる）と `t022_edge_first_scan_false`（`t020` に含まれる）を消しました。`x_contact_coil` の、`y_follows_x` と重なる 2 つの確認も消しました。
- `t056_jump_label_positions` のジャンプが結果に表れるようにしました。`WIRE` からのジャンプは `END_NET()` の後のラングを飛び越し、MC 領域の中の後ろ向きのジャンプは領域が ON の間に領域を 3 回実行します。どちらも回数を確認します。
- `f004`〜`f007` と `f022` の期待に、jiecc が `INVALID_SYNTAX` を出す字句（`'RungiecTmp'` など）を加えました。行番号は書きません。

### 文書 / Documentation

- Jiecc 9.4.0 が必要な理由を直しました。jiecc の前処理は同じ版の jiepp と同じで、`rungiec.iec` の条件式の `&&` / `||` / `!` には jiepp 1.4.0（Jiecc 9.4.0 の前処理）が要ります。テストの jiecunit v8.0.0 も Jiecc 9.4.0 を要ります。
- 確認した jiecc の版（Jiecc 9.4.0 と 9.6.0）を README・AGENTS.md・`docs/DESIGN.md` に書きました。
- jiepp 1.4.0 より古い jiepp では ST モードも展開できないことを、README・AGENTS.md・`docs/DESIGN.md` に書きました。
- `WIRE`・`ST_EXEC`・ジャンプの規則は `docs/REFERENCE.md` にまとめました。`docs/DESIGN.md` の U-10 / U-13 / U-14 は、REFERENCE の節へのリンクと、テストと lint の番号だけにしました。DESIGN だけに書いてあったこと（`ST_EXEC` の文の中の `{#include}` / `{#error}` の扱いなど、`LABEL()` を書ける位置、後ろ向きのジャンプの間のエッジ接点など）は REFERENCE に移しました。
- ツール（jiepp・jiecc・jiecunit）の説明と、例題 `automatic_door` の LD モードの XML の取り込みを確認した範囲は、README の「目的」だけに書き、ほかの文書と README のほかの箇所からはそこへリンクするようにしました。
- `docs/EXAMPLES.md` の `on_delay_timer` の抜粋に、例題のファイルにある `(* Wrong: ... *)` の行を加えました。

## 0.4.0 (2026-11-09)

`RUNGIEC_VERSION` は 400 です。

### 互換性に影響する変更 / Breaking changes

- 必要なツールを jiepp 1.4.0 と Jiecc 9.4.0 に上げました。`rungiec.iec` の版の検査は、`_JIECC_FULL_VER` が 90400 未満なら PP91 `Rungiec needs Jiecc 9.4.0 or later` にします（jiepp だけで展開するときは確認しません）。マクロの展開結果と公開マクロは変わりません。Jiecc 9.2.0 は前処理が jiepp 1.2.0 なので、下の条件式が PP51 になり、どちらのモードも展開できません（この版の検査も `&&` を使うため PP91 は出ません。0.6.0 で直しました）。
- テストの枠組み jiecunit（git submodule の `vendor/jiecunit`）を v7.0.0 にしました。jiecunit v7.0.0 には Jiecc 9.4.0 が必要です。`jiecc --run` では、集計の後に `halt` でスキャンを止めて終わります。
- `rungiec.iec` / `rungiec_st.iec` / `rungiec_ld.iec` の前処理の条件式（`{#if}` / `{#elif}` と `__assert` の条件）を、jiepp 1.4.0 の論理演算子 `&&` / `||` / `!` で書き直しました。jiepp 1.2.0 ではこの表記が PP51 になります。展開結果は変わりません。lint の LN8 は `\and\` / `\or\` / `\not\` も指摘するようになりました（`&&` / `||` / `!` を書く）。

### テスト / Tests

- `f025` / `f026`（`FB_BOX` / `FBT_BOX` の入力ピン・出力ピンが BOOL でない）の期待を、Jiecc 9.4.0 の `jiecc --run` が実行の前に行う型検査のエラー（`TYPE_ERROR`）の文言に合わせました。

## 0.2.0 (2026-11-02)

最初の公開版です。IEC 61131-3 のラダー図 (LD) を jiepp のマクロで書き、ST 言語に展開します。同じソースから IEC 61131-10 の LD XML も作れます（LD モード）。

### 必要なツール / Requirements

- 展開に必要なのは jiepp 1.2.0 です（実行ファイルは https://github.com/yunos0987/jiepp/releases ）。テストの実行と IEC 61131-10 の XML への変換には Jiecc 9.2.0 を使います。jiecc のホームページ（https://www.graviness.com/iec_61131-3/jiecc.html ）の配布アーカイブ（Windows は `jiecc.zip`、Linux は `jiecc.tgz`）には両方が入っています。
- `rungiec.iec` は jiepp のビルトイン `__assert`、名前付きカウンタ（`__counter` / `__counter_peek` / `__counter_set`）、`__nosplit` を `__has_builtin` で確認し、無い jiepp では PP91 になります。
- LD モードには、さらに jiepp のビルトイン `__xmlattr` / `__xmltext` / `__arg_lhs` / `__arg_rhs` / `__arg_dir` が必要です。この 5 つは jiepp 1.2.0（と Jiecc 9.2.0 の配布アーカイブの jiepp）にあります。古い jiepp で使えるのは ST モードだけです。
- どちらのモードも Jiecc 9.2.0 が必要です。ST モードの文は POU の本体に `{st}` / `{end}` で囲まずに並びます。jiecc の版が 9.2.0 より古いと、`rungiec.iec` が PP91 `Rungiec needs Jiecc 9.2.0 or later` にします（jiepp だけで展開するときは確認しません）。
- テストランナー（`tools/run_tests.py`）には Python 3.7 以上が必要です（標準ライブラリのみ）。

### 公開マクロ / Public macros

公開マクロは 49 個です。形と意味は [`docs/REFERENCE.md`](docs/REFERENCE.md) にあります。

- 宣言と POU の構成: `RUNGIEC_VAR()` / `RUNGIEC_VAR_TEMP()` / `RUNGIEC_VAR_NOEDGE()`、`BEGIN_RUNGIEC()` / `END_RUNGIEC()`
- ネットワークと結合子: `RUNG`、`SERIES`、`PARALLEL`
- 一般形のネットワーク（直並列で書けないブリッジ回路など）: `BEGIN_NET()` / `WIRE(from, to, ...)` / `END_NET()`
- 接点: `CONTACT` / `NOT_CONTACT`、エッジ接点 `RISE_CONTACT` / `FALL_CONTACT` / `NOT_RISE_CONTACT` / `NOT_FALL_CONTACT`、比較接点 `EQ_CONTACT` / `NE_CONTACT` / `GT_CONTACT` / `GE_CONTACT` / `LT_CONTACT` / `LE_CONTACT`
- コイル: `COIL` / `NOT_COIL` / `SET_COIL` / `RESET_COIL` / `RISE_COIL` / `FALL_COIL`
- 関数・FB の呼び出し: `FB_SCAN` / `FB_IN` / `FB_BOX` / `FB_EXEC` / `FB_ENO` / `FUN_EXEC` / `FUN_EXEC_RET` / `FUN_ENO` / `FUN_ENO_RET`。`FB_BOX(inst, in_pin, out_pin, args...)` は IEC のボックスの形で、後段のパワーが出力 `inst.out_pin` になります。型名付きの `FBT_SCAN` / `FBT_IN` / `FBT_BOX` / `FBT_EXEC` / `FBT_ENO` は第 2 引数に FB の型名を取り、LD モードではボックスの `typeName` に出します（ST モードの動作は `FB_*` と同じです）
- インライン ST: `ST_EXEC(文...)`。パワー ON のときだけ文を実行します。文の中の裸のカンマ（`case N of 1, 2:` など）も書けます。
- 実行制御: 入れ子にできるマスタコントロール `BEGIN_MC(条件...)` / `END_MC()`、`RETURN()`、ジャンプ `JMP(ラベル)` とラベル `LABEL(ラベル)`。展開後の ST のジャンプは `goto` で、`jiecc -t codesys` では `jmp` です。`jiecc -t omron` / `-t keyence` / `-t mitsubishi` では `JMP()` と `LABEL()` は前処理エラーです。`JMP()` か `RETURN()` を持つ `WIRE` は一般形のネットワークの最後の `WIRE` に置きます。

### LD モード / LD mode

- `-D RUNGIEC_LD`（jiecc / jiepp）か、`{#include 'rungiec.iec'}` の前の `{#define RUNGIEC_LD 1}` で、公開マクロが ST の代わりに IEC 61131-10 の LD XML の `<Rung>` を出します。ソースは ST モードと同じです。変換は `jiecc examples/<名前>.iec -I . -D RUNGIEC_LD -P -nC -t omron -o <名前>.omron.ld.xml` の形で、`<BodyContent xsi:type="LD">` の XML になります。
- 接点・コイル・直列・並列・一般形のネットワーク・ボックス 14 種・`ST_EXEC`（Omron の `smcext:InlineST`）・`BEGIN_MC` / `END_MC`（`MC` / `MCR` の `Block`）・`JMP()` / `LABEL()` / `RETURN()` を、`LdObject` / `FbdObject` の要素と接続にします。`JMP()` / `LABEL()` は LD モードではどのターゲットでも使えます。
- POU の形は両モード共通で、`BEGIN_RUNGIEC()` が LD モードでは `{ld}` を出します。利用者が include するのは入口 `rungiec.iec` だけです。`rungiec.iec` は共通部を定義し、末尾でモードの本体（ST モードは `rungiec_st.iec`、LD モードは `rungiec_ld.iec`）を include します。公開マクロは本体だけが定義します。`rungiec_ld.iec` の後半は `tools/gen_arity_table.py --ld` の生成部分です。
- ボックスの呼び出しの引数は名前付きだけです（位置指定は jiepp の PP81）。入れ子の深さ（`RUNGIEC_NEST_MAX` は 16 以下）、1 か所に合流する出力の数（新しい設定 `RUNGIEC_LD_FANIN_MAX`、既定 16、1〜32）、要素でない子（要素の後ろに続く式 `CONTACT(A) or B` を含む）と、空のオペランド・ラベル（`CONTACT()` / `JMP()`）を前処理で検査します。`FB_*` の FB のボックスの `Block` の `typeName` は空で、`FBT_*` では引数の型名で出ます。LD XML を取り込むツールによっては、FB のボックスに型名と、後段へつながる出力が必須のことがあり、そのときは `FBT_BOX` を使います。

### 設定とバージョン / Settings and version

- 設定パラメータ `RUNGIEC_ARITY_MAX`（項数の上限）、`RUNGIEC_NEST_MAX`（ネストの上限）、`RUNGIEC_EDGE_MAX`（POU ごとのエッジのスロットの個数）、`RUNGIEC_NODE_MAX`（ネットワークの節点番号の上限）、`RUNGIEC_MC_MAX`（`BEGIN_MC` の入れ子の上限）、LD モードの `RUNGIEC_LD`（モードの切り替え）と `RUNGIEC_LD_FANIN_MAX`（合流の数の上限）。`{#define}` か `-D` で指定します。
- バージョンのマクロ `RUNGIEC_VERSION_MAJOR` / `RUNGIEC_VERSION_MINOR` / `RUNGIEC_VERSION_REVISION` / `RUNGIEC_VERSION`（0.2.0 では 200）。

### 検査 / Checks

- 項数、空の子、エッジのスロットの個数、一般形のネットワークと MC 領域の対と順序、`WIRE` の節点番号（0〜64 の整数リテラル）、`BEGIN_RUNGIEC()` と `END_RUNGIEC()` の対、`BEGIN_MC` / `END_MC` をまたぐジャンプと同じラベルの 2 回を前処理で検査し、誤りは jiepp の PP91 になります。
- 要素の中に `RUNG` などの文マクロを書いた入れ子は、ST モードでは実行時フォールト、LD モードでは前処理エラーになります。

### ラダー図 XML の変換器 / LD XML converter

- `tools/xml2rungiec.py` は IEC 61131-10 の LD XML のラダー図を Rungiec の断片にし、`tools/rungiec2xml.py` は断片を標準の LD XML に戻します。ラングごとにアスキーアートのコメントを付け、変換できないラングは `(* @skipped N 理由 *)` のコメントで数えます。`tools/ld_xml_roundtrip.py` が往復を検査し、単体テストは `python -m unittest discover -s tools/ld_xml -p "test_*.py"` で実行します（標準ライブラリのみ。XSD の検査にだけ任意で lxml を使います）。

### テストと例題 / Tests and examples

- テスト 220 本（`tests/` の 208 本と、例題の確認 `tests/x_*.iec` の 12 本）と例題 12 本（`examples/`）。`python tools/run_tests.py` で実行します。ランナーは全例題を LD モードでも 4 ターゲットで変換し、期待値ファイル（`tests/expanded/<名前>.ld.xml`）との一致と、`tools/xml2rungiec.py` での往復を確認します。
- lint（`tools/lint_rungiec.py`。規則 LN0〜LN25）が、前処理と jiecc でエラーにならない書き間違い（最上位で `RUNG` を忘れた形、`RETURN()` と `JMP()` の位置、カンマの代わりの演算子、POU の中の順、ラベルの大文字小文字の違い、DSL を使う POU の `{st}` / `{end}` と `RUNGIEC_VAR*()` の前・`END_RUNGIEC()` の後の利用者の文、ボックスの位置指定の引数など）を検査します。`python tools/run_tests.py` がテストの前に実行し、`--no-lint` で省けます。
