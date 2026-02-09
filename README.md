# Django ToDo Phase1（ログインなし・1人用）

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

## Screenshot
![Screenshot](docs/screenshot.png)