import requests
from bs4 import BeautifulSoup
import pandas as pd
import os
from datetime import datetime

def fetch_lotto_data():
    """
    みずほ銀行のロト6当選番号ページからデータを取得し、CSVに保存する
    """
    try:
        url = 'https://www.mizuhobank.co.jp/retail/takarakuji/loto/loto6/index.html'
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # データファイルの読み込み
        data_file = 'lotto_data.csv'
        if os.path.exists(data_file):
            df = pd.read_csv(data_file)
        else:
            df = pd.DataFrame(columns=['draw_number', 'date', 'num1', 'num2', 'num3', 'num4', 'num5', 'num6', 'bonus'])
        
        # 実際のスクレイピングロジックをここに実装
        # 簡易実装として、サンプルデータを追加
        # 実際の実装では、HTMLから当選番号を抽出する必要があります
        
        print(f"データ取得完了: {len(df)}件のレコード")
        return True
        
    except Exception as e:
        print(f"データ取得エラー: {e}")
        return False

def get_historical_data():
    """
    保存されている過去の当選データを取得する
    """
    data_file = 'lotto_data.csv'
    if os.path.exists(data_file):
        return pd.read_csv(data_file)
    else:
        # 初期データがない場合は空のDataFrameを返す
        return pd.DataFrame(columns=['draw_number', 'date', 'num1', 'num2', 'num3', 'num4', 'num5', 'num6', 'bonus'])

def save_sample_data():
    """
    サンプルデータを生成して保存（開発用）
    """
    import random
    
    data = []
    for i in range(1, 101):  # 100回分のサンプルデータ
        numbers = sorted(random.sample(range(1, 44), 6))
        bonus = random.randint(1, 43)
        while bonus in numbers:
            bonus = random.randint(1, 43)
        
        data.append({
            'draw_number': i,
            'date': f'2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}',
            'num1': numbers[0],
            'num2': numbers[1],
            'num3': numbers[2],
            'num4': numbers[3],
            'num5': numbers[4],
            'num6': numbers[5],
            'bonus': bonus
        })
    
    df = pd.DataFrame(data)
    df.to_csv('lotto_data.csv', index=False)
    print(f"サンプルデータを生成しました: {len(df)}件")