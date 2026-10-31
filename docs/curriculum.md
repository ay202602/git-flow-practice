# GitFlow カリキュラム

日程は固定しません。チェックを付けながら、自分のペースで進めます（目安は1〜2週間）。
各ステップの後は必ず次の2つで確認します。

```powershell
git status
git log --oneline --graph --all
```

## 先に知っておくこと
- **main**: 公開・リリース済みのコードを置くブランチ。タグ(v1.0.0)はここに付ける
- **develop**: 次のリリースに向けた開発の統合先
- **feature/\***: 1つの機能を作る短命ブランチ。developから分岐し、developへ戻す
- **release/\***: リリース準備用。developから分岐し、main と develop の両方へ戻す
- **hotfix/\***: 本番の緊急修正用。mainから分岐し、main と develop の両方へ戻す
- **--no-ff**: 早送り(fast-forward)せず、必ずマージコミットを作るオプション。ブランチの存在が履歴に残る

### つまずきやすい点
- コミットが0件だとブランチは作れません。最初に main で初回コミットが必要です
- Windowsでは `LF will be replaced by CRLF` という警告が出ることがありますが、エラーではありません
- `--no-ff` マージではエディタ(VSCode)が開くことがあります。メッセージを確認してタブを閉じると完了します
- ブランチ切替は `git switch <name>`、作成して切替は `git switch -c <name>`（`git checkout -b` と同じ動き）
- 初回push時は `git push -u origin <branch>`（`-u` は追跡先の設定）。タグは `git push origin --tags` で別途pushします

---

## Phase 1: 基本

### Step 1. main と develop を作る
- [x] 完了

```powershell
git switch -c main            # すでにmainなら不要。ブランチ名は git branch --show-current で確認
git add .
git commit -m "chore: initial commit"
git switch -c develop
```
確認: graphに `main` と `develop` が同じコミットを指している。

### Step 2. feature を作って --no-ff で develop に戻す
- [x] 完了

```powershell
git switch -c feature/greeting develop
# src/greeting.py を作成して編集（内容は自分で用意）
git add src/greeting.py
git commit -m "feat: add greeting function"
git switch develop
git merge --no-ff feature/greeting
git branch -d feature/greeting
```
確認: graphに枝分かれとマージコミット(Merge branch 'feature/greeting')が見える。

### Step 3. release を作り、main にマージ → タグ → develop に戻す
- [ ] 完了

```powershell
git switch -c release/1.0.0 develop
# バージョン情報などを修正して commit（例: chore: bump version to 1.0.0）
git switch main
git merge --no-ff release/1.0.0
git tag -a v1.0.0 -m "release v1.0.0"
git switch develop
git merge --no-ff release/1.0.0
git branch -d release/1.0.0
```
確認: `main` に `tag: v1.0.0` が付き、`develop` にもreleaseの修正が入っている。

### Step 4. hotfix を main から作り、main → タグ → develop に戻す
- [ ] 完了

```powershell
git switch -c hotfix/1.0.1 main
# バグ修正を commit（例: fix: correct greeting message）
git switch main
git merge --no-ff hotfix/1.0.1
git tag -a v1.0.1 -m "hotfix v1.0.1"
git switch develop
git merge --no-ff hotfix/1.0.1
git branch -d hotfix/1.0.1
```
確認: `main` に `v1.0.1`、`develop` にもfix が入っている。

### Step 5. GitHub に push して枝分かれを確認
- [ ] 完了

```powershell
git remote add origin <GitHubのリポジトリURL>
git push -u origin main
git push -u origin develop
git push origin --tags
git log --oneline --graph --all
```
確認: GitHub上でブランチ2本とタグ2つが見える。

---

## Phase 2: 追加課題
- [ ] コンフリクトを意図的に起こして手動解決する（`/gitflow-drill conflict`）
- [ ] restore を試す（`/gitflow-drill restore`）
- [ ] reset を試す（`/gitflow-drill reset`）。push済みの履歴には使わない
- [ ] revert を試す（`/gitflow-drill revert`）
- [ ] Pull Request で feature → develop をマージする（GitHub上で操作）
- [ ] GitHub Flow（feature → PR → main）を10分だけ試し、Git Flowとの違いを体感する

## Phase 3: 合格確認
自分の言葉で説明する（`/gitflow-log` で記録）。
- [ ] なぜreleaseとhotfixはmainとdevelopの両方にマージするのか
- [ ] --no-ffを付けるときと付けないときで、履歴がどう変わるか
- [ ] 個人リポジトリでGit FlowよりGitHub Flowが向く理由
