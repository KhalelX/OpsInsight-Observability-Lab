import time
from fastapi import FastAPI
from starlette.responses import Response

from prometheus_client import (
    Counter,
    Histogram,
    generate_latest,
    CONTENT_TYPE_LATEST,
)

app = FastAPI(title="OpsInsight API", version="1.0.0")

REQUESTS = Counter(
    "http_requests_total",
    "Total de requests HTTP",
    ["method", "handler", "status"],
)

LATENCY = Histogram(
    "http_request_duration_seconds",
    "Duração das requests HTTP em segundos",
    ["handler"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.middleware("http")
async def metrics_middleware(request, call_next):
    start = time.time()
    response = await call_next(request)
    duration = time.time() - start

    handler = request.url.path
    status = str(response.status_code)

    LATENCY.labels(handler=handler).observe(duration)
    REQUESTS.labels(method=request.method, handler=handler, status=f"{status[0]}xx").inc()

    return response