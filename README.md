# Django ToDo（ログインなし・1人用）

## Overview
Djangoの学習用に作った、ログインなしのシンプルなToDoアプリです。

## Requirements
- Python 3.11.x
- Git（任意）
- Windows + PowerShell（この手順はWindows向け）

## Setup（ローカル起動手順）
```powershell
# 1) 作業フォルダへ
cd C:\work\django-todo-phase1

# 2) venv有効化
.\.venv\Scripts\Activate.ps1

# 3) 依存インストール
pip install -r requirements.txt

# 4) DBマイグレーション
python manage.py migrate

# 5) 起動
python manage.py runserver
```

ブラウザで以下を開く：
- 一覧（追加フォーム）：http://127.0.0.1:8000/
- 管理画面：http://127.0.0.1:8000/admin/

## Usage（使い方）
- 追加：トップページのフォームから追加（タイトル必須）
- 一覧：未完了→完了の順。締切あり→締切なし。締切に応じて色/バッジ表示
- 編集：一覧の「編集」から更新
- 削除：一覧の「削除」→ 確認画面 → 削除
- 完了切替：一覧の「完了 / 未完了に戻す」
- 完了の表示切替：「未完了のみ表示 / 完了も表示」
- 完了の一括削除：「完了を一括削除」→ 確認 → 削除

## Features
### Phase1
- Create：追加（タイトル必須）
- Read：一覧（締切順、締切なしは後ろ）
- Update：編集
- Delete：削除（確認画面あり）

### Phase1.5
- 完了フラグ（is_done）追加
- 一覧からワンクリックで完了/未完了を切替（POST）

### Phase2
- 期限の強調表示（期限切れ / 今日 / もうすぐ）
- 期限までの残り日数表示（あと◯日 / ◯日超過）
- 完了ToDoは薄く表示＋期限強調は無効化
- 完了ToDoの表示/非表示切替（show_done）
- 完了ToDoの一括削除（確認画面あり）

## Screenshot
![Screenshot](docs/screenshot.png)
