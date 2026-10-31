# 学習進捗

チェックリストの本体は [curriculum.md](curriculum.md) です。ここには日々の記録とつまずきを残します。
`/gitflow-log` で追記できます。

## 合格基準: 現時点の自分の説明
1. release/hotfixを両方にマージする理由: release内の変更（Rとする）は、マージ前はrelease/1.0.0にしか存在しない。mainとdevelopの両方にマージしないと、developにRのコミットが足りなくなる。足りないと、次のreleaseをmainにマージするときに、mainに入れたRの内容とずれが生じる（コンフリクトになる）（前回: developにリリースの記録を残すため、と記録目的だと勘違いしていた）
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

### 2026-10-31
- **やったこと**
  - ステップ3: releaseを作り、mainにマージ→タグ→developに戻した
  - なぜreleaseはmainとdevelopの両方にマージするのかを、自分なりの言葉で説明した
- **使ったコマンド**: git switch / git switch -c / git add / git commit -m / git merge --no-ff / git tag -a -m / git branch -d / git branch / git status / git log --oneline --graph --all
- **つまずいた点（分かるまで後で質問したい）**
  - git graphの見方
  - mergeの詳しい仕組み
  - なぜreleaseはmainとdevelopの両方にマージするのか
- **分かったこと**
  - git graph: `*` はコミット、列は履歴の流れ。`|\` は親が2つのマージコミット、`|/` は枝分かれの起点。上ほど新しく下ほど古い
  - merge: マージコミットの親は2つ。1番目はマージを実行したときにいたブランチの先端、2番目は取り込んだブランチの先端（例: 3cde355 は 7ad24bb と 01d37f1、1cdcd8a は a2cbf55 と 01d37f1）
  - fast-forward との違い: fast-forward はコミットを作らず付箋を動かすだけ。`--no-ff` はマージコミットを作るので、枝分かれして main と develop の両方に入れたことが履歴から読み取れる
  - release を両方にマージする理由: release 内の変更（R）は、両方にマージしないと develop に足りなくなり、次の release を main にマージするときにずれて衝突する
