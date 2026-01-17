from flask import Flask, render_template, request, jsonify
from scraper import fetch_lotto_data, save_sample_data
from model import predict_numbers, get_statistics
import os

app = Flask(__name__)

# 初回起動時にサンプルデータを生成
if not os.path.exists('lotto_data.csv'):
    save_sample_data()

@app.route('/')
def index():
    """
    メインページの表示
    """
    try:
        recommended_numbers = predict_numbers()
        stats = get_statistics()
        return render_template('index.html', 
                             numbers=recommended_numbers,
                             stats=stats)
    except Exception as e:
        print(f"エラー: {e}")
        return render_template('index.html', 
                             numbers=[1, 2, 3, 4, 5, 6],
                             stats=None,
                             error=str(e))

@app.route('/load', methods=['POST'])
def load_data():
    """
    最新データを取得してお勧め番号を再計算
    """
    try:
        # 最新データを取得
        success = fetch_lotto_data()
        
        # お勧め番号を再計算
        recommended_numbers = predict_numbers()
        stats = get_statistics()
        
        return jsonify({
            'success': success,
            'numbers': recommended_numbers,
            'stats': stats,
            'message': 'データを更新しました' if success else 'データ取得に失敗しました'
        })
    except Exception as e:
        print(f"エラー: {e}")
        return jsonify({
            'success': False,
            'error': str(e),
            'message': 'エラーが発生しました'
        }), 500

@app.route('/regenerate', methods=['POST'])
def regenerate():
    """
    お勧め番号を再生成
    """
    try:
        recommended_numbers = predict_numbers()
        return jsonify({
            'success': True,
            'numbers': recommended_numbers
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True)