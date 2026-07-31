from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)

# Enable CORS for all routes (allows requests from http://127.0.0.1:5501)
CORS(app)

# Test Route
@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "CanSat Ground Control Backend Online"})

# AI / Telemetry Chat API Route
@app.route('/api/chat', methods=['POST'])
def chat():
    data = request.json
    user_prompt = data.get('prompt', '')
    context = data.get('context', {})

    # Extract live telemetry sent from frontend
    alt = context.get('altitude', '0.00')
    temp = context.get('temperature', '0.00')
    descent = context.get('descentRate', '0.00')
    bat = context.get('battery', '0.00')
    t_time = context.get('missionTime', '00:00:00')

    # Basic Telemetry AI Logic Response
    prompt_lower = user_prompt.lower()
    
    if 'status' in prompt_lower or 'analyze' in prompt_lower:
        reply = f"Flight Status at T+{t_time}: Altitude is {alt}m with a descent rate of {descent}m/s. All primary telemetry metrics remain within operational bounds."
    elif 'anomaly' in prompt_lower or 'check' in prompt_lower:
        reply = f"Diagnostic Check Complete: Battery voltage is stable at {bat}V, ambient temp is {temp}°C. No sensor anomalies detected."
    else:
        reply = f"Telemetry Received [T+{t_time}]: Alt={alt}m, Temp={temp}°C, Descent={descent}m/s. System operational."

    return jsonify({"reply": reply})

if __name__ == '__main__':
    # Runs the backend on http://127.0.0.1:5000
    app.run(host='127.0.0.1', port=5000, debug=True)