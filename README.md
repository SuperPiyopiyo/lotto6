# ロト6予測システム

AIを活用したロト6の当選番号予測システムです。

## 機能

### 主要機能
- 📊 **過去データの学習**: 当選結果を分析し、傾向を把握
- 🎯 **おすすめ番号生成**: 統計分析に基づいた予測番号を提示
- 🔄 **最新データ取得**: ボタンひとつで最新情報を更新
- 📈 **統計情報表示**: 頻出番号やパターン分析結果を表示

### 分析手法
- 番号の出現頻度分析
- 連続番号パターン分析
- 奇数偶数バランス分析
- 範囲分布分析（1-15, 16-30, 31-43）
- 最近のデータへの重み付け

## セットアップ

### 必要な環境
- Python 3.8以上

### インストール手順

1. リポジトリのクローン
```bash
git clone <repository-url>
cd lotto6_app
```

2. 仮想環境の作成
```bash
python -m venv lotto6-env
```

3. 仮想環境の有効化
- Windows:
```bash
lotto6-env\Scripts\activate
```
- Mac/Linux:
```bash
source lotto6-env/bin/activate
```

4. 依存パッケージのインストール
```bash
pip install -r requirements.txt
```

## 使い方

1. アプリケーションの起動
```bash
python app.py
```

2. ブラウザでアクセス
```
http://127.0.0.1:5000
```

3. 機能の利用
- **最新データ取得**: 最新の当選情報を取得して分析を更新
- **番号を再生成**: 別パターンのおすすめ番号を生成

## ファイル構成

```
lotto6_app/
├── app.py              # Flaskアプリケーション（メイン）
├── model.py            # 予測モデル・統計分析
├── scraper.py          # データ取得・保存
├── requirements.txt    # 依存パッケージ
├── lotto_data.csv      # 当選データ（自動生成）
├── templates/
│   └── index.html     # UIフロントエンド
└── lotto6-env/        # 仮想環境
```

## 技術スタック

- **バックエンド**: Flask 3.1.2
- **データ分析**: pandas, numpy, scikit-learn
- **Web スクレイピング**: BeautifulSoup4, requests
- **フロントエンド**: HTML5, CSS3, JavaScript (Vanilla)

## 注意事項

- このシステムは統計分析に基づく予測であり、当選を保証するものではありません
- 実際の当選データ取得には、対象サイトの利用規約を確認してください
- 開発サーバーです。本番環境では Gunicorn などのWSGIサーバーを使用してください

## ライセンス

MIT License
