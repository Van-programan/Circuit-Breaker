from flask import Flask, jsonify

app = Flask(__name__)

config = {
    "service_available": True,
}

@app.get('/api/data')
def get_data():
    if not config["service_available"]:
        return jsonify({"message": "Ошибка сервера"}), 500
    else:
        return jsonify({"message": f"Успешный ответ"}), 200

@app.post('/available/<state>')
def set_availability(state):
    config["service_available"] = state.lower() == "true"
    return jsonify({"service_available": config["service_available"]}), 200

if __name__ == '__main__':
    app.run(port=5000)