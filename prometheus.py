from prometheus_client import start_http_server, Summary, Counter, Gauge, Histogram
import time
import random

REQUEST_TIME = Summary('request_processing_seconds', 'Tempo gasto processando a requisição')

REQUEST_COUNT = Counter('api_request_total', 'Número total de requisições', ['endpoint', 'method', 'status'])

ERROR_COUNT = Counter('api_errors_total', 'Número total de erros', ['error_type'])

CONNECTIONS_ACTIVE = Gauge('db_active_connections', 'Número de conexões no banco')

REQUEST_LATENCY = Histogram('request_latency_seconds', 'Latência das requisições', buckets=[0.1, 0.5, 1, 2, 5, 10])

@REQUEST_TIME.time()
def process_request(endpoint, method):
    duration = random.uniform(0.1, 2)
    time.sleep(duration)

    status = random.choice([200, 400, 500])
    REQUEST_COUNT.labels(endpoint=endpoint, method=method, status=status).inc()

    if status == 500:
        ERROR_COUNT.labels(error_type = "InternalServerError").inc()
        raise Exception("Erro de servidor")

    CONNECTIONS_ACTIVE.set(random.randint(0,10))

    REQUEST_LATENCY.observe(duration)

    return f"Response from {endpoint} with status {status}"

if __name__ == "__main__":
    start_http_server(8080)
    print("Servidor de métricas rodando na porta 8080")

    while True:
        try:
            process_request(endpoint="api/v1/resource", method="GET")
        except Exception as e:
            print(e)