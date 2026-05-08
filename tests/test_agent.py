import json
from pathlib import Path

from hermes_agent.agent import build_parser, load_config, load_tasks, run_once, start_agent


def test_load_config_reads_json(tmp_path: Path) -> None:
    config_path = tmp_path / "config.json"
    payload = {"agent_name": "Hermes", "environment": "test", "routing": {"default_queue": "ops"}}
    config_path.write_text(json.dumps(payload), encoding="utf-8")

    loaded = load_config(config_path)

    assert loaded == payload


def test_load_tasks_reads_task_list(tmp_path: Path) -> None:
    tasks_path = tmp_path / "tasks.json"
    tasks_path.write_text(json.dumps([{"kind": "intake", "payload": {"ticket_id": "T-1"}}]), encoding="utf-8")

    tasks = load_tasks(tasks_path)

    assert len(tasks) == 1
    assert tasks[0].kind == "intake"


def test_start_agent_formats_message(tmp_path: Path) -> None:
    config_path = tmp_path / "config.json"
    config_path.write_text(
        json.dumps({"agent_name": "Hermes", "environment": "test", "routing": {"default_queue": "ops"}}),
        encoding="utf-8",
    )

    message = start_agent(config_path)

    assert message == "Hermes started in test (default queue: ops)"


def test_run_once_dispatches_tasks(tmp_path: Path) -> None:
    tasks_path = tmp_path / "tasks.json"
    tasks_path.write_text(json.dumps([{"kind": "intake", "payload": {"ticket_id": "T-2"}}]), encoding="utf-8")

    outcomes = run_once(tasks_path)

    assert outcomes == ["intake:T-2"]


def test_build_parser_accepts_config_flag() -> None:
    parser = build_parser()
    args = parser.parse_args(["--config", "custom.json", "--tasks", "tasks.json"])

    assert args.config == Path("custom.json")
    assert args.tasks == Path("tasks.json")
