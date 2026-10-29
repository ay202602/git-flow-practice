---
name: gitflow-drill
description: コンフリクト解決とrestore/reset/revertの練習問題を出す。引数にconflict, restore, reset, revertのいずれかを指定する。
---

# gitflow-drill

引数（`conflict` / `restore` / `reset` / `revert`）に応じた練習シナリオを1つ出題します。
git操作はClaudeが代行せず、ユーザーが1コマンドずつ実行します。引数がなければ、どれにするか質問します。

## 共通ルール
- 準備コマンドを1ステップずつ提示し、実行結果（`git status` と `git log --oneline --graph --all`）を貼ってもらう
- 解決のヒントは段階的に出す。まず自力で考えてもらい、詰まったら次のヒントを出す
- 出てきた新しい用語やオプションは、初学者向けに説明する
- 練習対象は `src/greeting.py` など小さなPythonファイルを使う
- push済みの履歴に `--force` は使わない

## conflict（コンフリクト）
1. `feature/conflict-a` と `feature/conflict-b` を develop から作り、同じ行を別の内容で変更してコミットさせる
2. 片方を develop に `--no-ff` でマージ → もう片方をマージして衝突を起こす
3. `git status` で衝突ファイルを確認させる
4. マーカーの読み方を説明する
   - `<<<<<<< HEAD` から `=======` までが今のブランチ側
   - `=======` から `>>>>>>>` までがマージしてきた側
5. 手動で編集してマーカーを消し、`git add` → `git commit` で完了させる
6. 中断したいときは `git merge --abort` で元に戻せることも伝える

## restore（作業ツリー・ステージの取り消し）
- 未コミットの変更を `git restore <file>` で破棄（戻せないので注意）
- `git add` したものを `git restore --staged <file>` でステージから外す
- この2つの違いを、変更前後の `git status` で確認させる

## reset（コミットを巻き戻す）※未pushのコミットだけに使う
- `git reset --soft HEAD~1` : コミットだけ取り消し、変更はステージに残る
- `git reset --mixed HEAD~1` : コミットとステージを取り消し、変更はファイルに残る（既定）
- `git reset --hard HEAD~1` : 変更ごと消える（危険）
- 3つを順に試し、毎回 `git status` と `git log` の違いを確認させる
- 誤って消したときは `git reflog` で戻せることを紹介する

## revert（打ち消しコミットを追加）※push済みの履歴はこちらを使う
- `git revert <commit>` で、過去のコミットを打ち消す新しいコミットを作る
- 履歴は書き換わらないので、push済みでも安全であることを説明する
- reset との違いをまとめさせる（履歴が消えるか、残るか）
