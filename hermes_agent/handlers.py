from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class Task:
    kind: str
    payload: dict[str, Any]
    priority: str = "normal"


class TaskHandler:
    def handle(self, task: Task) -> str:
        raise NotImplementedError


class IntakeHandler(TaskHandler):
    def handle(self, task: Task) -> str:
        ticket_id = task.payload.get("ticket_id", "unknown")
        return f"intake:{ticket_id}"


class EscalationHandler(TaskHandler):
    def handle(self, task: Task) -> str:
        incident_id = task.payload.get("incident_id", "unknown")
        return f"escalation:{incident_id}"


class NotificationHandler(TaskHandler):
    def handle(self, task: Task) -> str:
        channel = task.payload.get("channel", "email")
        return f"notification:{channel}"


def default_handler_registry() -> dict[str, TaskHandler]:
    return {
        "intake": IntakeHandler(),
        "escalation": EscalationHandler(),
        "notification": NotificationHandler(),
    }
