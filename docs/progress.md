# 学習進捗

チェックリストの本体は [curriculum.md](curriculum.md) です。ここには日々の記録とつまずきを残します。
`/gitflow-log` で追記できます。

## 合格基準: 現時点の自分の説明
1. release/hotfixを両方にマージする理由: mainとdevelopにマージしないと、releaseの場合はdevelop側に古いバージョンが残ったままになり、コミット履歴にずれが生じる。hotfixはdevelop側にバグが残った状態（直したコミットがない）になる。develop側に直っていないコードがあるまま release/1.1.0 をmainにマージすると、バグが治った部分のコード内容が合わずコンフリクトが発生する（前回: hotfixも対象に含め、developにバグが残る点を説明した。今回: 「ずれ」を、次のreleaseをmainにマージしたときのコンフリクトという具体的な結果で説明できた。11/04: コンフリクト演習後も変化なし。11/12: 「releaseはdevelopに古いバージョンのままコミットが進む。hotfixはdevelopに致命的なバグが残ったまま進む」と説明。main側にマージする理由は未記入）
   - 補足（Claudeより）: コンフリクトになるのは同じ箇所を両側が変えた場合のみ。触れていなければ無言でマージが成功する。developは次のreleaseの元なので、修正が無いとバグが次のreleaseや新機能に残る。コンフリクト解決でdevelop側を選ぶと、直したバグがmainで復活する
2. --no-ffの有無による履歴の違い: --no-ff ではマージコミットができる。グラフの形は今回の場合は feature/greeting が枝分かれした。付けない場合は develop の付箋を前に進める。グラフの形は一直線になる（前回: 未記入。11/04: コンフリクト演習後も変化なし。11/09: 「早送りできる場面でもマージコミットを作る」「グラフが分岐した形で残る」と説明。PRのSquash/Rebaseは一直線になると予想できた。マージコミット1つで取り消せる理由は忘れていた。11/12: 「早送りできる場面でもマージコミットができる」「グラフはマージコミットで分岐し、どのブランチでコミットしたか視覚的に分かる」「revertが1回で済む」と説明。`--no-ff` なしの履歴は未記入）
   - 補足（11/09 Claudeより）: マージコミットが「機能のまとまり」を1つのコミットで表すため、`git revert -m 1` で1回で取り消せる。早送りだと各コミットが並ぶだけで、まとまりが履歴から読めない。Squashは全コミットを1つに潰し、Rebaseは各コミットを付け替える（ハッシュが変わる）。どちらもマージコミットは作らない
3. 個人開発でGitHub Flowが向く理由: 個人開発では複数人が並行して開発することや複数バージョンで保守する必要性が無いため、1人でPRで確認すればmainを常に安定した状態に保てるため（前回: 未記入）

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

### 2026-11-02
- **やったこと**
  - ステップ4: hotfixブランチをmainから分岐し、修正後にmainとdevelopにマージした
- **使ったコマンド**: git switch / git merge / git status / git log --oneline --graph --all / git tag
- **つまずいた点（学習できた点）**
  - 特になし
- **分かったこと**
  - hotfixとreleaseで分岐点が異なる（hotfixはmainから、releaseはdevelopから）
  - hotfixのコミットをmainとdevelop両方にマージする理由は、2つのブランチの履歴にずれが生じ、developに修正前のバグが残るから

### 2026-11-03
- **やったこと**
  - ステップ5: リモートリポジトリの紐づけを行い、ブランチとタグを確認した
- **使ったコマンド**: git status / git remote -v / git branch -vv / git ls-remote --heads --tags origin / git log --oneline origin/main..main / git tag -n / git switch main / git push / git push origin --tags
- **つまずいた点（学習できた点）**
  - 特になし
- **分かったこと**
  - `git branch -vv` の `ahead` の意味（ローカルがリモートより先に進んでいるコミット数）
  - `git log --oneline origin/main..main` の `..` の意味（左にはなく右にあるコミットを表示する）
  - developブランチにmain側のマージコミットがある
    - 補足（Claudeより）: 3cde355 が develop に入ったのは release 経由ではなく、hotfix を develop にマージしたとき（6955efd）。hotfix は 3cde355 から分岐したため、取り込むと一緒に履歴に入る

### 2026-11-04
- **やったこと**
  - Phase 2: コンフリクトの練習（`/gitflow-drill conflict`）
  - `feature/conflict-a` と `feature/conflict-b` を develop から作り、`src/greeting.py` の同じ行を別の内容にして、`--no-ff` でマージして衝突を起こした
  - マーカーを手で消して解決し、マージを完了させた
- **使ったコマンド**: git switch -c / git add / git commit -m / git commit / git merge --no-ff / git branch -m / git branch -d / git diff --check / git status / git log --oneline --graph --all
- **つまずいた点（学習できた点）**
  - 特になし
- **分かったこと**
  1. コンフリクトは、ブランチごとに同じファイルの行を変えたときに発生する。A を先にマージして衝突しなかったのは、develop が分岐点から一度も進んでいなかったから
  2. `<<<<<<< HEAD` は今いるブランチ（develop）で、`>>>>>>> feature/conflict-b` はマージしてきた B 側の変更
  3. `git add` しないと、Git にコンフリクトが解決したことを伝えられない
    - 補足（Claudeより）: 衝突するのは同じ行（または隣り合う行）を別々に変えたときだけ。別の行なら自動でマージされる。マーカーの `HEAD` はブランチ名ではなく「今チェックアウトしている側」を指す

### 2026-11-05
- **やったこと**
  - Phase 2: restore / reset / revert の練習（`/gitflow-drill restore` `reset` `revert`）
  - restore: git restore と git restore --staged の使い分けと違い
  - reset: soft、mixed、hardの使い分けとそれぞれの違い
  - revert: resetとrevertの違い、push後のコミットにrevertを使う理由
- **使ったコマンド**: git restore / git restore --staged / git restore --staged --worktree / git reset --soft / git reset --mixed / git reset --hard / git reflog / git revert HEAD / git diff / git status / git log --oneline --graph --all
- **つまずいた点（学習できた点）**
  - 特になし
- **分かったこと**
  - restore
    1. 作業ツリー、ステージ、コミットの意味
    2. `--staged` はステージ済みのコミットを作業ツリーに戻すコマンド
    3. `--staged` と `--worktree` を使って1回でステージと作業ツリーの変更を取り消しできる
  - reset
    1. `--soft` `--mixed` `--hard` の使い分けとそれぞれの挙動の違い
    2. `--hard` を使わない方がいい理由（コミット、ステージ、作業ツリーすべて消すコマンドのため）
    3. `git reflog` で戻すことができるが、期限があること
  - revert
    1. `reset` と `revert` の違い
    2. push済みのコミットには `revert` を使う理由
    3. resetでpush済みのコミットを消すと、手元の履歴とリモート側の履歴にずれが生じ、push拒否される。`--force` を使って修正できるが、別PCの履歴を壊す可能性があるため使わない
    - 補足（Claudeより）: `--staged` が戻すのは「コミット」ではなく、ステージに載せた変更。コピー元は最新のコミット、コピー先がステージで、ファイルの中身は変わらない。また reset は `--soft` でも履歴（コミットの並び）は消える。`--soft` で残るのは変更の内容。`--hard` でも、コミット済みの内容なら reflog で戻せる。戻せないのは、一度もコミットしていない変更

### 2026-11-09
- **やったこと**
  - Phase 2: Pull Request の練習
  1. developからfeatureブランチを作成
  2. featureブランチ内のコミット変更
  3. コミット＋プッシュ
  4. GitHub上でPR→マージ
- **使ったコマンド**: git switch / git log / git branch / git fetch / git status
  - 補足（Claudeより）: 他に git pull / git add / git commit / git push -u / git branch -d / git fetch --prune も使った
- **つまずいた点（学習できた点）**
  - 特になし
- **分かったこと**
  - PRのタイトルはConventional Commits形式で記述する
  - GitHub上で操作した後は、ローカル側でブランチを削除し、developブランチをプルする
    - 補足（Claudeより）: PR #1 を「Create a merge commit」でマージした（e7f11a9）。ローカルの `--no-ff` と同じ履歴の形になり、違いはマージ前にWeb上で差分とコンフリクトの有無を確認できる点。リモートのブランチ削除後は `git fetch --prune` で追跡情報も消す

### 2026-11-10
- **やったこと**
  - Phase 2: GitHub Flowを試した。`main` から `feature/github-flow-practice` を作成し、READMEを1コミット。pushしてPR #2（base は `main`）を作成し、GitHub上でマージ後にブランチを削除。ローカルを `git pull` と `git fetch --prune` で同期した
- **使ったコマンド**: git switch / git pull / git switch -c / git add / git commit -m / git push -u origin / git branch -d / git fetch --prune / git status / git log --oneline --graph --all
  - 補足（Claudeより）: 記録の更新中に、`main` に未コミットの `docs/` 変更を持ったまま `git switch develop` してエラーになった。`main` と `develop` で `docs/` の内容が違ったため。`git restore` で破棄し、`develop` 上でやり直した
- **つまずいた点（学習できた点）**
  - 特になし
- **分かったこと**
  1. GitFlowとGitHubFlowの違い
  2. 個人開発でGitHubFlowの方が向いている理由
    - 補足（Claudeより）: 今回は `main` から分岐したため、`develop` の変更が入らず、`main` と `develop` が分かれたままになった。2つのモデルを同じリポジトリで混ぜた結果。未コミットの変更があるときにブランチを切り替えると、ファイルの内容が違う場合は `would be overwritten by checkout` で止まる（変更を失わないための安全装置）

### 2026-11-12
- **やったこと**
  - Phase 3: 合格確認。「releaseとhotfixはmainとdevelopの両方にマージする理由」と「`--no-ff` の有無で履歴はどう変わるか」を自分の言葉で説明した
- **使ったコマンド**: なし
- **つまずいた点（学習できた点）**
  - 完璧に答えられなかった
    - 補足（Claudeより）: 問1はmain側にマージする理由（本番反映とタグ付けでリリースを確定する）、問2は `--no-ff` なしの履歴（一直線になり、機能のまとまりが読めない）が抜けていた
- **分かったこと**
  1. `git revert -m 1` の `-m 1` の意味
  2. 修正済みのバグが復活する仕組み
    - 補足（Claudeより）: `-m 1` は、マージコミットの親のうち1番目（マージ先、例: develop）を残す指定。2番目（取り込んだfeature側）の変更が取り消される。バグ復活は、developにhotfixが入らないまま次のreleaseを切り、mainへマージ・解決するときにdevelop側の古いコードが選ばれると起きる
