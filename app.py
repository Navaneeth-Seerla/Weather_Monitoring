from flask import Flask, render_template, request, jsonify
import requests
from prometheus_flask_exporter import PrometheusMetrics

app = Flask(__name__)

# ✅ Enable Prometheus monitoring
metrics = PrometheusMetrics(app)
metrics.info('app_info', 'Weather Flask App with Prometheus monitoring', version='1.0.0')

# Weather API endpoint
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/weather', methods=['GET'])
def get_weather():
    city = request.args.get('city')
    if not city:
        return jsonify({'error': 'City parameter is required'}), 400
    
    api_key = "e691aac292d3427c98d174106251607"  # Replace this
    url = f"http://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"

    try:
        response = requests.get(url)
        data = response.json()
        return jsonify({
            'city': data['location']['name'],
            'country': data['location']['country'],
            'temperature': data['current']['temp_c'],
            'condition': data['current']['condition']['text'],
            'icon': data['current']['condition']['icon']
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000)