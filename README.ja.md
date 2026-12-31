# Worldbuilding Agent Workbench

世界構築・自然・キャラクター・クリエイティブの16候補を、全部導入するのでなく選べる形にまとめた調査キットです。

[English](README.md) • [固定SHAと用途詳細](docs/SOURCES.md) • [検証基準](docs/VALIDATION.md) • [都市映像・後処理の事例研究](docs/CINEMATIC_LIGHTING.md)

**確認範囲：上流の公開メタデータ・固定コミットのREADME。** 提示された scottstts/NeDO は404。同作者の NeDO-Web-Sim を関連候補として記録し、改名とは断定していません。上流の実行・インストール・統合・性能実測は未実施。第三者コード・スキル・素材・モデル・音源は同梱しません。

## 制作フロー

```mermaid
flowchart LR
  A[資料・目標] --> B[歩ける環境]
  B --> C[地形・材質]
  C --> D[天候・自然]
  D --> E[キャラ・動き]
  E --> F[カメラ・出力]
  F --> G[独立レビュー]
  G -->|差し戻し| C
```

## オフライン選択CLI

Python 3.11以上・標準ライブラリのみ。上流を起動しません。

```sh
python3 workbench.py validate
python3 workbench.py list --category nature
python3 workbench.py plan --profile browser-world
python3 workbench.py plan --profile cinematic
python3 workbench.py plan --profile deformation
python3 -m unittest discover -s tests -v
```

15件は正式リポジトリを確定し、1件は関連候補。GitHubの既定ブランチSHAと最新の非プレリリース（存在する場合）を記録しています。パッケージの検証や互換性とは別です。

MVPは地形を1つ、描画方式を1つ、カメラ動作と品質ゲートを先に固定。次に水・植物・動物などを1種類ずつ足して、実環境で性能差を測ります。

独自のコード・文書はMIT。各上流、モデル、録音、素材の条件は個別に確認します。特に3D Animator Liteはスキル再配布を制限しているためリンクのみです。
