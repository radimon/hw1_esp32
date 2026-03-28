from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

# 核心邏輯：統一處理資料寫入
def save_to_db(temp, hum):
    try:
        conn = sqlite3.connect('aiotdb.db')
        cursor = conn.cursor()
        cursor.execute("INSERT INTO sensors (temperature, humidity) VALUES (?, ?)", (temp, hum))
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        print(f"資料庫錯誤: {e}")
        return False

# 方式一：支援原本的 ESP32 與 index.html (JSON POST)
@app.route('/update_sensor', methods=['POST'])
def update_sensor():
    data = request.json
    temp = data.get('temperature')
    hum = data.get('humidity')
    if save_to_db(temp, hum):
        return jsonify({"status": "success"}), 200
    return jsonify({"status": "error"}), 500

# 方式二：支援你記憶中的網址輸入 (GET)
# 網址格式：http://你的IP:5000/add?temp=35&hum=35
@app.route('/add', methods=['GET'])
def add_data_get():
    temp = request.args.get('temp')
    hum = request.args.get('hum')
    if temp and hum:
        if save_to_db(temp, hum):
            return f"<h1>成功！</h1><p>已存入資料庫：溫度 {temp}, 濕度 {hum}</p>", 200
    return "<h1>錯誤</h1><p>請在網址後加上參數，例如：/add?temp=35&hum=35</p>", 400

if __name__ == '__main__':
    # 這裡確保 host='0.0.0.0' 讓外部設備能連入
    app.run(host='0.0.0.0', port=5000, debug=True)