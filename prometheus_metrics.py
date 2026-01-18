from prometheus_flask_exporter import PrometheusMetrics

def setup_metrics(app):
    metrics = PrometheusMetrics(app)
    metrics.counter(
        'weather_requests_total', 
        'Total requests for /weather endpoint',
        labels={'endpoint': lambda: '/weather'}
    )
