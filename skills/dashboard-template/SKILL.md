---
name: dashboard-template
description: 定義済みJSONから週次のKPI・推移・内訳を静的HTMLで高速に作る。毎回UIを生成し直さず、社内の週報やダッシュボードを繰り返し更新したいときに使う。
---

# Dashboard template

対象者、判断したいこと、指標の定義・単位、出典、確定期間、比較期間、更新頻度、閲覧範囲を先に整理する。不明な必須情報は推測しない。まず架空データまたは承認された集計データだけで検証する。

[入力仕様とサンプル](references/input.md)を参照し、定義済みJSONならLLMによる再設計をせずに次のコマンドを実行する。

```sh
python3 scripts/render.py input.json dashboard.html
```

Skillフォルダを作業ディレクトリとするか、スクリプトの絶対パスを指定する。HTMLは単体で閲覧でき、外部通信やAPI呼び出しは行わない。既存の入力や出力の上書きは意図を確認する。

- 同じ入力から同じHTMLを生成し、期間・指標・単位・出典を表示する。
- 未取得日は0に置き換えず、週合計・比較率を欠測時に表示しない。比較元が0の場合も比較率を表示しない。
- 集計値の意味が期間内の加算に適する指標だけを使う。期間ユニークユーザー、比率、平均値は日別の和にしない。
- グラフを色だけで説明せず、値を表でも確認できるようにする。小さな画面で読みやすいことを確認する。
- 入力整理にかかった時間とレンダリングの時間を分けて記録する。新しいデータに差し替えて同じテンプレートを利用できたかも確認する。

Apple HIGの[Charting data](https://developer.apple.com/design/human-interface-guidelines/charting-data)や[Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility)を設計の参考にする。Webとしての準拠は保証しない。

自動取得・外部公開・権限拡大は別の作業。非公開情報を含むHTMLを公開場所に保存しない。新規サービスや有料APIを導入しない。
