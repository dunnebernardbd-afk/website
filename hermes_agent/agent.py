from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from hermes_agent.handlers import Task, TaskHandler, default_handler_registry


def load_config(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_tasks(path: Path) -> list[Task]:
    with path.open("r", encoding="utf-8") as file:
        payload = json.load(file)
    return [
        Task(kind=item["kind"], payload=item.get("payload", {}), priority=item.get("priority", "normal"))
        for item in payload
    ]


def dispatch_task(task: Task, handlers: dict[str, TaskHandler]) -> str:
    handler = handlers.get(task.kind)
    if handler is None:
        raise ValueError(f"No handler registered for task kind: {task.kind}")
    return handler.handle(task)


def run_once(tasks_path: Path, handlers: dict[str, TaskHandler] | None = None) -> list[str]:
    registry = handlers or default_handler_registry()
    tasks = load_tasks(tasks_path)
    return [dispatch_task(task, registry) for task in tasks]


def start_agent(config_path: Path, tasks_path: Path | None = None) -> str:
    config = load_config(config_path)
    name = config.get("agent_name", "Hermes Agent")
    environment = config.get("environment", "development")
    queue = config.get("routing", {}).get("default_queue", "general")

    if tasks_path is None:
        return f"{name} started in {environment} (default queue: {queue})"

    outcomes = run_once(tasks_path)
    return f"{name} processed {len(outcomes)} task(s) in {environment} (default queue: {queue})"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Start Hermes Agent")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("hermes_agent/config.example.json"),
        help="Path to Hermes Agent JSON config",
    )
    parser.add_argument(
        "--tasks",
        type=Path,
        default=None,
        help="Optional path to a JSON task list to process once",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    message = start_agent(args.config, args.tasks)
    print(message)


if __name__ == "__main__":
    main()
