from datetime import datetime
from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field

EditorialStatus = Literal["idea", "drafting", "editing", "ready"]
DraftStatus = Literal["drafting", "editing", "ready", "scheduled"]


class EditorialItemCreate(BaseModel):
    title: str = Field(min_length=3, max_length=140)
    assignee: str = Field(min_length=2, max_length=60)
    due_at: datetime
    status: EditorialStatus = "idea"
    notes: str | None = Field(default=None, max_length=300)


class EditorialItem(EditorialItemCreate):
    id: UUID
    created_at: datetime


class DraftCreate(BaseModel):
    title: str = Field(min_length=3, max_length=140)
    author: str = Field(min_length=2, max_length=60)
    status: DraftStatus = "drafting"


class Draft(BaseModel):
    id: UUID
    title: str
    author: str
    status: DraftStatus
    created_at: datetime


class IssueScheduleRequest(BaseModel):
    draft_id: UUID
    publish_at: datetime


class IssueSchedule(BaseModel):
    id: UUID
    draft_id: UUID
    publish_at: datetime
    created_at: datetime
