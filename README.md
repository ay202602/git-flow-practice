# git-flow-practice

## 概要
GitFlowの必要知識を学習し、取得する練習用リポジトリ

## 目的
素のgitコマンド（`git flow` 拡張なし）でGitFlowを実践し、コマンド操作でのバージョン管理を理解する。期間は1〜2週間。
Claude Code をGitFlowの専属講師として活用し、自分が理解できるまで学習をした。

## 学習の状態と今後の運用方針
- **学習完了日**：2026-11-12（木）
- **今後の運用方針**：アーカイブとして保存、Git運用はGitHub Flowを採用、`develop` は削除予定

## 学習したこと
- 各ブランチの役割（ `main` / `develop` / `feature` / `release` / `hotfix`）
- 各gitコマンドの操作方法（ `git add` / `git commit -m` / `git branch` 等）
- gitコマンドのショートオプション（ `-m` / `-c` / `-d` 等）
- `git log --oneline --graph --all` の使い方、実行時のグラフの読み取り方
- `restore` / `reset` / `revert` の使い方
- `git reset` のモードオプションの使い方(`--soft` / `--mixed` / `--hard` )
- コンフリクトの仕組み、対処方法
- PR (Pull Request) のやり方、仕組み

## 自分で理解したこと
- `release` / `hotfix` を `main` と `develop` 両方にマージする理由
  - `release` を両方にマージする理由： `develop` に変更が入らず、次の `release` を `main` へのマージ時に衝突する
  - `hotfix` を両方にマージする理由： 例えば `main` のみにマージすると、`develop` 側にバグが残った状態になり、次の `release` → `main` でのマージ時にバグが復活する
  - `main` にマージする理由：本番環境への反映とタグ付けでリリースを確定させるため

- `--no-ff` の有無による履歴の見え方の違い
  - **あり**：マージコミットで履歴が枝分かれする（`git revert -m 1` にて1回で取り消せる）
  - **なし**：履歴が一直線になる

- GitFlow と GitHub Flow の違い
  - **GitFlow**：`develop` とリリース用ブランチを運用する複数開発向けのブランチ運用
  - **GitHub Flow**：`main` と 機能追加用のブランチ + PR のみ

- GitHub Flowが個人開発に向いている理由（個人開発ではチームでの並行開発や複数バージョンを保守する必要がないため）
- コンフリクトが起こる理由、対処方法
- VSCode内のGUIでのgit操作とコマンド操作の違い

## つまずいた所
- `git log --oneline --graph --all` で実行した履歴（グラフ）の読み取り方
- `release` / `hotfix` を `main` と `develop` 両方にマージする理由への理解
- `--no-ff`（fast-forward：早送り） をする時と、しない時の履歴の残り方、fast-forward（早送り）の意味についての理解

## 成果物の案内
- `docs/progress.md`：合格基準と学習記録の記述
- `docs/curriculum.md`：Claude Codeが提案したカリキュラム（Phase1：基本 / Phase2：追加課題 / Phase3：合格確認）
- タグ(`v1.0.0` / `v1.0.1`)：練習用タグ（タグ付けの練習）
- `src/greeting.py` / `src/version.py`：git練習用ファイル（コミット、コンフリクト練習）

## 構成
- [docs/curriculum.md](docs/curriculum.md): 学習ステップ（チェックリスト）
- [docs/progress.md](docs/progress.md): 進捗と振り返り
- `CLAUDE.md`: Claude Codeへの学習支援ルール
- `.claude/skills/`: 学習用skill

## 使い方（再挑戦する場合）
1. `docs/curriculum.md` のStep 1から順に、コマンドを自分で実行する
2. 各ステップ後に `git status` と `git log --oneline --graph --all` で確認する
3. 区切りで `/gitflow-log` を使って振り返りを記録する
4. 基本ステップ後に `/gitflow-drill conflict` などで追加課題に取り組む

GitHub Flow practice
