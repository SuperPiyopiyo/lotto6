import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from collections import Counter
import os

def analyze_frequency(data):
    """
    各番号の出現頻度を分析
    """
    all_numbers = []
    for _, row in data.iterrows():
        all_numbers.extend([row['num1'], row['num2'], row['num3'], 
                          row['num4'], row['num5'], row['num6']])
    
    frequency = Counter(all_numbers)
    return frequency

def analyze_patterns(data):
    """
    パターン分析（連続番号、奇数偶数のバランスなど）
    """
    patterns = {
        'consecutive': [],
        'odd_even_ratio': [],
        'range_distribution': []
    }
    
    for _, row in data.iterrows():
        numbers = sorted([row['num1'], row['num2'], row['num3'], 
                         row['num4'], row['num5'], row['num6']])
        
        # 連続番号のカウント
        consecutive_count = sum(1 for i in range(len(numbers)-1) 
                               if numbers[i+1] - numbers[i] == 1)
        patterns['consecutive'].append(consecutive_count)
        
        # 奇数偶数の比率
        odd_count = sum(1 for n in numbers if n % 2 == 1)
        patterns['odd_even_ratio'].append(odd_count)
        
        # 範囲分布（1-15, 16-30, 31-43）
        low = sum(1 for n in numbers if n <= 15)
        mid = sum(1 for n in numbers if 16 <= n <= 30)
        high = sum(1 for n in numbers if n >= 31)
        patterns['range_distribution'].append((low, mid, high))
    
    return patterns

def predict_numbers():
    """
    学習したモデルを使っておすすめ番号を生成
    """
    from scraper import get_historical_data
    
    # データの読み込み
    data = get_historical_data()
    
    if len(data) == 0:
        # データがない場合はランダムな番号を返す
        return sorted(np.random.choice(range(1, 44), 6, replace=False).tolist())
    
    # 頻度分析
    frequency = analyze_frequency(data)
    
    # パターン分析
    patterns = analyze_patterns(data)
    
    # 頻出番号の重み付け
    # 最近のデータにより高い重みを付ける
    recent_data = data.tail(30)  # 最新30回分
    recent_frequency = analyze_frequency(recent_data)
    
    # スコアリング: 頻度 + 最近の出現
    scores = {}
    for num in range(1, 44):
        all_freq = frequency.get(num, 0)
        recent_freq = recent_frequency.get(num, 0)
        scores[num] = all_freq * 0.6 + recent_freq * 0.4
    
    # 上位候補を取得
    candidates = sorted(scores.items(), key=lambda x: x[1], reverse=True)
    
    # パターンを考慮した選択
    # 奇数偶数のバランス（平均的に3:3程度）
    avg_odd_count = np.mean(patterns['odd_even_ratio'])
    target_odd = round(avg_odd_count)
    
    # 番号を選択
    selected = []
    odd_count = 0
    even_count = 0
    
    for num, score in candidates:
        if len(selected) >= 6:
            break
        
        is_odd = num % 2 == 1
        
        # バランスを考慮
        if is_odd and odd_count < target_odd:
            selected.append(num)
            odd_count += 1
        elif not is_odd and even_count < (6 - target_odd):
            selected.append(num)
            even_count += 1
        elif len(selected) + (6 - odd_count - even_count) <= 6:
            # 残り枠を埋める
            selected.append(num)
            if is_odd:
                odd_count += 1
            else:
                even_count += 1
    
    # 不足分をランダムで補完
    while len(selected) < 6:
        remaining = [n for n in range(1, 44) if n not in selected]
        selected.append(np.random.choice(remaining))
    
    return sorted(selected[:6])

def get_statistics():
    """
    統計情報を取得
    """
    from scraper import get_historical_data
    
    data = get_historical_data()
    
    if len(data) == 0:
        return None
    
    frequency = analyze_frequency(data)
    patterns = analyze_patterns(data)
    
    # 最頻出番号トップ10
    top_numbers = sorted(frequency.items(), key=lambda x: x[1], reverse=True)[:10]
    
    # 平均連続番号数
    avg_consecutive = np.mean(patterns['consecutive'])
    
    # 平均奇数個数
    avg_odd = np.mean(patterns['odd_even_ratio'])
    
    return {
        'total_draws': len(data),
        'top_numbers': top_numbers,
        'avg_consecutive': avg_consecutive,
        'avg_odd_count': avg_odd
    }