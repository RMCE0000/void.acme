from __future__ import annotations

from datetime import datetime, timedelta, timezone
from threading import Lock
from uuid import uuid4

from .schemas import Draft, DraftCreate, EditorialItem, EditorialItemCreate, IssueSchedule, IssueScheduleRequest


class InMemoryWorkflowStore:
    def __init__(self) -> None:
        self._lock = Lock()
        now = datetime.now(timezone.utc)
        seed_editorial = EditorialItem(
            id=uuid4(),
            title="Meme market roundup",
            assignee="Rin",
            due_at=now + timedelta(days=1),
            status="drafting",
            notes="Track culture beats from this week.",
            created_at=now,
        )
        seed_draft = Draft(
            id=uuid4(),
            title="How absurdity became product strategy",
            author="Ari",
            status="editing",
            created_at=now,
        )
        self.editorial_items = [seed_editorial]
        self.drafts = [seed_draft]
        self.issue_queue: list[IssueSchedule] = []

    def list_editorial(self) -> list[EditorialItem]:
        with self._lock:
            return list(self.editorial_items)

    def create_editorial(self, payload: EditorialItemCreate) -> EditorialItem:
        with self._lock:
            item = EditorialItem(id=uuid4(), created_at=datetime.now(timezone.utc), **payload.model_dump())
            self.editorial_items.append(item)
            return item

    def list_drafts(self) -> list[Draft]:
        with self._lock:
            return list(self.drafts)

    def create_draft(self, payload: DraftCreate) -> Draft:
        with self._lock:
            draft = Draft(id=uuid4(), created_at=datetime.now(timezone.utc), **payload.model_dump())
            self.drafts.append(draft)
            return draft

    def schedule_issue(self, payload: IssueScheduleRequest) -> IssueSchedule:
        with self._lock:
            if not any(d.id == payload.draft_id for d in self.drafts):
                raise KeyError(payload.draft_id)
            schedule = IssueSchedule(
                id=uuid4(),
                draft_id=payload.draft_id,
                publish_at=payload.publish_at,
                created_at=datetime.now(timezone.utc),
            )
            self.issue_queue.append(schedule)
            return schedule


store = InMemoryWorkflowStore()
