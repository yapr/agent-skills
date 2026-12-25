# agent-skills

開発・自動化に使う、再利用可能なエージェント向けSkill集です。

## 状態と導入

2026-11-07時点の5種類に加え、dashboard-templateの試作を用意しています。配置は `skills/<skill-name>/SKILL.md` です。
導入前に対象Skillとライセンスの状態を確認し、プロジェクト内で実行してください。

```sh
npx skills add yapr/agent-skills --skill build-in-public -a codex
```

このコマンドはmainからの導入例です。この経路の実行確認はまだ行っていません。導入前にSkillを確認してください。[公式CLI](https://github.com/vercel-labs/skills)は既定でプロジェクト内に導入します。全体へ導入する場合だけ `-g` を指定します。

ローカルの確認には、一時プロジェクトで次を使います。

```sh
npx skills@1.7.4 add /absolute/path/to/agent-skills --skill build-in-public -a codex -y
```

PR時点の検証記録は次のとおりです。今回の状態整理で再実行したものではありません。

- `build-in-public` / `ship-project` / `plan-roadmap`: 隔離したプロジェクトへのCodex用ファイル配置と、原本との一致を確認済み。
- `activity-report` / `analytics-setup`: 隔離したプロジェクトへのClaude Code用ファイル配置を確認済み。生成・dry-run・モックや架空データを使うテストも確認済み。
- ファイルを導入できることと、実エージェントで一連の作業が動くことは別です。mainからの導入、実アカウントでの操作・送信、自然言語からの発動は未検証です。

各Skillの手順と未確認事項は、下のREADME・確認ケースを参照してください。

## Skill

| Skill | 用途 |
| --- | --- |
| [build-in-public](skills/build-in-public/SKILL.md) | 指定した開発履歴から、事実と機密情報を確認した公開用の下書きを作る。投稿はしない。 |
| [analytics-setup](skills/analytics-setup/SKILL.md) | GTM＋GA4の棚卸し・再利用・導入計画と検証を支援する。 |
| [activity-report](skills/activity-report/SKILL.md) | GitHubの作業報告・年表を図解し、確認後にSlackへ送る。[導入手順](skills/activity-report/README.md) |
| [ship-project](skills/ship-project/SKILL.md) | リリース前の根拠と残件を整理する。公開操作はしない。 |
| [plan-roadmap](skills/plan-roadmap/SKILL.md) | ヒアリングからゴールへの道筋を作り、調査Issue・SMARTなサブIssueと依存関係に落とす。[ローカルで試す手順](skills/plan-roadmap/README.md) |
| [dashboard-template](skills/dashboard-template/SKILL.md) | 定義済みの日別JSONから、外部通信なしで週次ダッシュボードHTMLを作る（試作）。 |

`plan-roadmap` は、例えば「〇〇を実現する道筋を相談しながら作り、GitHubの親IssueとサブIssueの案にして」と依頼できます。まず目的と制約を確認し、未決定の方向性は調査Issueへ分けます。[架空の分解例](skills/plan-roadmap/references/example.md)と[確認ケース](tests/plan-roadmap.md)もあります。

## 利用・貢献

対象範囲と読者を指定して、エージェントに `build-in-public` の使用を依頼してください。Skillはアクセス権や実行許可を与えません。リポジトリのルールと実行環境の権限に従います。

変更は通常PRで提案し、具体例・主張の根拠・検証結果・制約を添えてください。認証情報、非公開URL、顧客情報、内部運用コード、非公開資料の転載は含めません。自動投稿・デプロイは対象外です。

## ライセンス

MITは提案段階で、未採用です。LICENSEによる利用許諾はまだありません。オープンソースとしての再利用を案内する前に、管理者のライセンス判断が必要です。公開されているだけでは再利用の許可にはなりません。
