from flask import Flask, request, jsonify
from datetime import datetime, timedelta

app = Flask(__name__)

# храним IP и время запроса
requests_log = []


# --- quicksort ---
def quicksort(arr):
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]

    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quicksort(left) + middle + quicksort(right)


# --- middleware-like логирование ---
def log_request(ip):
    now = datetime.utcnow()
    requests_log.append((ip, now))


# --- POST /sort ---
@app.route('/sort', methods=['POST'])
def sort_numbers():
    data = request.get_json()

    if not data or 'array' not in data:
        return jsonify({'error': 'array field required'}), 400

    try:
        arr = data['array']
        sorted_arr = quicksort(arr)
    except Exception:
        return jsonify({'error': 'invalid data'}), 400

    log_request(request.remote_addr)

    return jsonify({'sorted': sorted_arr})


# --- GET /status ---
@app.route('/status', methods=['GET'])
def status():
    now = datetime.utcnow()
    one_hour_ago = now - timedelta(hours=1)

    # фильтруем только за последний час
    recent = [ip for ip, t in requests_log if t > one_hour_ago]

    unique_ips = set(recent)

    log_request(request.remote_addr)

    return jsonify({
        'unique_ips_last_hour': len(unique_ips)
    })


# --- health ---
@app.route('/health')
def health():
    return "OK"


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)