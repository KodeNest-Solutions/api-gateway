# api-gateway

Small FastAPI gateway for the weekly GitHub standup workflow.

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Test

```bash
pytest
```

- api-gateway develop branch aligned after sprint history seeding
