from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Enables frontend to communicate with backend cross-origin

@app.route('/api/submit', methods=['POST'])
def handle_form():
    data = request.json
    username = data.get('username', 'Guest')
    email = data.get('email', 'Not provided')

    # Process data (Simulating a database save or check)
    return jsonify({
        "status": "success",
        "message": f"Data received for {username} ({email}) successfully!"
    }), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
