from flask import Flask, request, jsonify

app = Flask(__name__)

tipke = []

@app.route('/')
def index():
    return tipke

@app.route('/data', methods=['POST'])
def save_data():
    data = request.json
    print("Prejeti podatki:", data)   # da vidiš kaj dobiš
    tipke.extend(data["keys"])
    return jsonify({"status": "saved"})

if __name__ == '__main__':
    app.run(port=5000, debug=True)
