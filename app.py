from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

TG_TOKEN = os.environ.get('TG_TOKEN')
TG_CHAT  = os.environ.get('TG_CHAT')

@app.route('/')
def index():
    return 'Asia Chaikhana Server OK', 200

@app.route('/order', methods=['POST'])
def order():
    data = request.get_json(silent=True) or {}
    message = data.get('message', '')
    if not message:
        return jsonify({'ok': False, 'error': 'no message'}), 400
    try:
        r = requests.post(
            f'https://api.telegram.org/bot{TG_TOKEN}/sendMessage',
            json={'chat_id': TG_CHAT, 'text': message, 'parse_mode': 'HTML'},
            timeout=10
        )
        return jsonify({'ok': r.ok}), 200
    except Exception as e:
        return jsonify({'ok': False, 'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
