from pydantic import BaseModel


class ActivityItem(BaseModel):
    repo: str
    actor: str
    kind: str
    title: str
    url: str | None = None


class StandupRequest(BaseModel):
    activity: list[ActivityItem]


class PersonSummary(BaseModel):
    name: str
    username: str
    worked_on: list[str]
    follow_ups: list[str] = []


class StandupSummary(BaseModel):
    org: str
    repos: list[str]
    people: list[PersonSummary]
    caveat: str
