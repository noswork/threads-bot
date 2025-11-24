import os
from flask import Flask, request
import requests

app = Flask(__name__)

# 從環境變數讀取設定 (這樣才安全)
ACCESS_TOKEN = os.environ.get('ACCESS_TOKEN')
VERIFY_TOKEN = os.environ.get('VERIFY_TOKEN', 'my_secret_pass') # 預設密碼

@app.route('/')
def home():
    return "Threads Bot is Running!", 200

# 1. Meta Webhook 驗證 (GET)
@app.route('/webhook', methods=['GET'])
def verify_webhook():
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')

    if mode and token:
        if mode == 'subscribe' and token == VERIFY_TOKEN:
            return challenge, 200
    return 'Forbidden', 403

# 2. 接收通知 (POST)
@app.route('/webhook', methods=['POST'])
def handle_event():
    data = request.json
    # 這裡先簡單打印出來，確認有收到
    print("收到 Webhook:", data) 
    
    # 未來在這裡加入解析 JSON 和回覆的邏輯
    
    return 'EVENT_RECEIVED', 200

if __name__ == '__main__':
    app.run(port=5000)