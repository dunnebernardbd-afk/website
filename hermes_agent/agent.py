from __future__ import annotations

import argparse
import json
from pathlib import Path


def load_config(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as file:
        return json.load(file)


def start_agent(config_path: Path) -> str:
    config = load_config(config_path)
    name = config.get("agent_name", "Hermes Agent")
    environment = config.get("environment", "development")
    queue = config.get("routing", {}).get("default_queue", "general")
    return f"{name} started in {environment} (default queue: {queue})"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Start Hermes Agent")
    parser.add_argument(
        "--config",
        type=Path,
        default=Path("hermes_agent/config.example.json"),
        help="Path to Hermes Agent JSON config",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    message = start_agent(args.config)
    print(message)


if __name__ == "__main__":
    main()
