# Model serving

A small production-style API around the champion model.

| Concern | How it is handled |
|---|---|
| Input validation | Pydantic ranges per sensor; invalid input returns HTTP 422 |
| Safe extrapolation | Plausible-but-unseen inputs are served with `out_of_training_range: true` |
| Reproducibility | Model artifact stores features, version, metrics and training ranges |
| Health and metadata | `/health`, `/metadata` for load balancers and audits |
| Container | Non-root user, health check, model trained at build time from committed data |
| Tests | `tests/test_api.py` exercises every endpoint with FastAPI's test client |

```bash
# from 01-ai-ml-internship/
cd src && python -m ccpp_ml.train --quick && cd ..          # or the full run
CCPP_MODEL_PATH=models/ccpp_champion_quick.joblib PYTHONPATH=src:. uvicorn serving.app:app --port 8000

curl -s localhost:8000/predict -H 'content-type: application/json' \
  -d '{"AT": 14.96, "V": 41.76, "AP": 1024.07, "RH": 73.17}'
```

Docker (not built in the environment where this was authored; the build needs Docker Hub access):
```bash
docker build -f serving/Dockerfile -t ccpp-api .
docker run -p 8000:8000 ccpp-api
```
Note: the Docker image uses the `--quick` model (baselines only) to keep builds fast; for the tuned champion, train with the full run and mount `models/ccpp_champion.joblib` with `CCPP_MODEL_PATH`.
