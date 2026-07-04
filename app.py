from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify(message="Flask app running on AWS EC2 via Docker!")

@app.route('/health')
def health():
    return jsonify(status="healthy"), 200

@app.route('/echo', methods=['POST'])
def echo():
    data = request.get_json()
    return jsonify(you_sent=data), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
