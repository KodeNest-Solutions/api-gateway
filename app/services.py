from collections import defaultdict

from .config import settings
from .models import ActivityItem, PersonSummary, StandupSummary


def build_standup_summary(activity: list[ActivityItem]) -> StandupSummary:
    grouped: dict[str, list[str]] = defaultdict(list)

    for item in activity:
        if item.actor not in settings.users:
            continue
        grouped[item.actor].append(f"{item.repo}: {item.kind} — {item.title}")

    people: list[PersonSummary] = []
    for username, name in settings.users.items():
        worked_on = grouped.get(username, []) or ["No visible GitHub activity in this window."]
        follow_ups = [] if grouped.get(username) else ["Confirm whether work happened outside GitHub."]
        people.append(PersonSummary(name=name, username=username, worked_on=worked_on, follow_ups=follow_ups))

    return StandupSummary(
        org=settings.org,
        repos=settings.repos,
        people=people,
        caveat="This summary only reflects visible GitHub commits and PR activity; it is not a performance ranking.",
    )
