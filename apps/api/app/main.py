from fastapi import FastAPI, HTTPException

from .config import settings
from .schemas import Draft, DraftCreate, EditorialItem, EditorialItemCreate, IssueSchedule, IssueScheduleRequest
from .store import store

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="Editorial operations API for void.acme's Substack suite",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "environment": settings.environment}


@app.get("/editorial/calendar", response_model=list[EditorialItem])
def list_editorial_calendar() -> list[EditorialItem]:
    return store.list_editorial()


@app.post("/editorial/calendar", response_model=EditorialItem, status_code=201)
def create_editorial_item(payload: EditorialItemCreate) -> EditorialItem:
    return store.create_editorial(payload)


@app.get("/drafts", response_model=list[Draft])
def list_drafts() -> list[Draft]:
    return store.list_drafts()


@app.post("/drafts", response_model=Draft, status_code=201)
def create_draft(payload: DraftCreate) -> Draft:
    return store.create_draft(payload)


@app.post("/issues/schedule", response_model=IssueSchedule, status_code=201)
def schedule_issue(payload: IssueScheduleRequest) -> IssueSchedule:
    try:
        return store.schedule_issue(payload)
    except KeyError as err:
        raise HTTPException(status_code=404, detail=f"Draft not found: {err.args[0]}") from err
