# Hermes Agent Setup

This repository now includes a minimal starter implementation for **Hermes Agent**.

## What's Included
- `hermes_agent/agent.py`: CLI entrypoint and startup flow.
- `hermes_agent/config.example.json`: example configuration file.
- `hermes_agent/__init__.py`: package marker.

## Quick Start
1. Run the agent with the included example config:
   ```bash
   python -m hermes_agent.agent --config hermes_agent/config.example.json
   ```
2. Create your own config by copying the example and editing values.

## Configuration Keys
- `agent_name`: display name for the agent.
- `environment`: runtime environment (e.g., development, staging, production).
- `log_level`: desired logging level.
- `routing.default_queue`: standard queue/channel for requests.
- `routing.priority_queue`: high-priority queue/channel.
- `features.auto_acknowledge`: auto-acknowledge incoming requests.
- `features.escalation_enabled`: enable escalation for urgent requests.
