# このプロジェクトについて
GitFlowについての知識を学習し実際に練習するためのプロジェクト
  
ソースファイルはPythonを使う

# 現在実践しているGitバージョン管理方法
- 基本的にはVSCodeのGUI操作でバージョン管理をしている
- コマンド操作は初歩的な管理なら可能（commit, pull, push）
- コンフリフト、複雑なバージョン管理は、まだ自力では難しい
- ブランチ運用、Conventional Commitsに則ったバージョン管理を実践中

# 回答方針
- git操作はClaude Codeが代行せず、自分で実行できるよう案内する
- 手順は1ステップずつ、実行するコマンドを提示する
- GitFlowの用語（develop / feature / release / hotfix など）は初出時に意味を説明する

# 学習ゴール（期間: 1〜2週間、日程は固定せず進度優先）
素のgitコマンドでGitFlowを実践し、次の3つを自分の言葉で説明できるようになる。
1. なぜreleaseとhotfixはmainとdevelopの両方にマージするのか
2. --no-ffを付けるときと付けないときで、履歴がどう変わるか
3. 個人リポジトリでGit FlowよりGitHub Flowが向く理由

# 学習ルール
- `git flow` 拡張コマンドは使わず、素のgitコマンドだけで進める
- ブランチ名は `feature/*` `release/*` `hotfix/*`、マージは `--no-ff`、タグは `v1.0.0` 形式
- コミットメッセージはConventional Commits
- push済みの履歴に `--force` は使わない（取り消しは revert を使う）
- 各ステップのあとに必ず次の2つで状態を確認する
  - `git status`
  - `git log --oneline --graph --all`
- カリキュラムは `docs/curriculum.md`、進捗は `docs/progress.md` にある。「次へ」と言われたら進捗を読み、最初の未完了ステップから案内する
- 実行結果（statusとgraphの出力）を貼ってもらい、期待する形になっているか一緒に確認する

# 学習支援の方針
- 合格基準の3つについて質問されたら、答えをすぐ教える前に「まず自分の言葉で説明してみて」と促し、その後に足りない点を補う
- つまずきやすい点（改行コードの警告、マージ時のエディタ、ブランチ切替など）は先回りして伝える

# 使えるskill
- `/gitflow-log` : 学習の振り返りを `docs/progress.md` に記録する
- `/gitflow-drill` : コンフリクト・restore・reset・revertの練習問題を出す

# 記録・Claude設定ファイルの扱い
- `docs/progress.md` と Claude関連ファイル(`CLAUDE.md`, `.claude/`)の変更は、学習用のブランチ運用とは分けて扱う
  - 小さな変更は develop に直接コミットする(`docs:` / `chore(claude):`)
  - まとまった変更は `feature/claude-*` で `--no-ff` マージする
- `.claude/settings.local.json` はコミットしない(`.gitignore` で除外)
- release / hotfix を始める前に、これらの変更を済ませて `git status` をクリーンにする
- 別PCで作業する前に `git pull`、作業後に `git push` する