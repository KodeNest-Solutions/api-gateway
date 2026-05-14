from fastapi import FastAPI

from .config import settings
from .models import StandupRequest, StandupSummary
from .services import build_standup_summary

app = FastAPI(title="KodeNest API Gateway", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/repos")
def repos() -> dict[str, object]:
    return {"org": settings.org, "repos": settings.repos}


@app.get("/team")
def team() -> dict[str, str]:
    return settings.users


@app.post("/standup/summary", response_model=StandupSummary)
def standup_summary(payload: StandupRequest) -> StandupSummary:
    return build_standup_summary(payload.activity)
