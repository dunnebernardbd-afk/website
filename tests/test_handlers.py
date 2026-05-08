import pytest

from hermes_agent.agent import dispatch_task
from hermes_agent.handlers import Task, default_handler_registry


def test_dispatches_intake_task() -> None:
    result = dispatch_task(Task(kind="intake", payload={"ticket_id": "T-100"}), default_handler_registry())
    assert result == "intake:T-100"


def test_dispatch_unknown_task_raises() -> None:
    with pytest.raises(ValueError, match="No handler registered"):
        dispatch_task(Task(kind="unknown", payload={}), default_handler_registry())
