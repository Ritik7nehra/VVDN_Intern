# Build from the 01-ai-ml-internship folder:  docker build -f serving/Dockerfile -t ccpp-api .
FROM python:3.12-slim AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app

COPY serving/requirements-serve.txt .
RUN pip install --no-cache-dir -r requirements-serve.txt

COPY src/ccpp_ml ./src/ccpp_ml
COPY data ./data
COPY serving ./serving
RUN mkdir -p /app/models /app/experiments

# Train the model at build time so the image is self-contained and reproducible from the committed data.
ENV PYTHONPATH=/app/src:/app
RUN python -c "import ccpp_ml; assert ccpp_ml.DATA_PATH.exists(), ccpp_ml.DATA_PATH" && python -m ccpp_ml.train --quick

ENV CCPP_MODEL_PATH=/app/models/ccpp_champion_quick.joblib
RUN useradd --create-home appuser && chown -R appuser /app
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"
CMD ["uvicorn", "serving.app:app", "--host", "0.0.0.0", "--port", "8000"]
