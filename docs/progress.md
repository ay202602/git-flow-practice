# 学習進捗

チェックリストの本体は [curriculum.md](curriculum.md) です。ここには日々の記録とつまずきを残します。
`/gitflow-log` で追記できます。

## 合格基準: 現時点の自分の説明
1. release/hotfixを両方にマージする理由: （未記入）
2. --no-ffの有無による履歴の違い: --no-ff ではマージコミットができる。グラフの形は今回の場合は feature/greeting が枝分かれした。付けない場合は develop の付箋を前に進める。グラフの形は一直線になる（前回: 未記入）
3. 個人開発でGitHub Flowが向く理由: （未記入）

## 記録
<!-- 新しい記録は下に追記 -->

### 2026-10-30
- **やったこと**
  - ステップ1: mainとdevelopブランチの作成、gitコマンドの操作
  - ステップ2: feature/greetingを作成し、コミットして `--no-ff` でdevelopにマージした
- **使ったコマンド**: git branch / git switch / git switch -c / git add / git commit -m / git branch -d / git status / git log --oneline --graph --all / git merge --no-ff
- **つまずいた点（学習できた点）**
  - HEADの意味
  - fast-forward と no-ff の違いと状況別の使い分け
  - gitコマンドのオプション（-m や -c 等）の理解
- **分かったこと**
  1. HEADは現在作業中のブランチを指す
  2. `--no-ff` は機能ごとのコミットを枝分かれさせて、まとまりを見える化する。また取り消しが1回で済む
  3. コミットは記録、ブランチはコミットにつける付箋のようなもの
