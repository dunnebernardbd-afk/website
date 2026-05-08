# Hermes Agent Setup

Hermes Agent now supports **one-shot task processing** so you can run realistic flows immediately.

## What You Can Do Now
1. Run startup-only mode:
   ```bash
   python -m hermes_agent.agent --config hermes_agent/config.example.json
   ```
2. Run one-shot processing mode with sample tasks:
   ```bash
   python -m hermes_agent.agent --config hermes_agent/config.example.json --tasks hermes_agent/tasks.example.json
   ```

## New in This Version
- `--tasks` CLI option for processing a JSON task list once.
- `load_tasks(...)` to parse task envelopes.
- `run_once(...)` to dispatch each task with the handler registry.
- `hermes_agent/tasks.example.json` so you can test end-to-end quickly.

## Task Format
Each task in the JSON list should look like:
```json
{"kind": "intake", "payload": {"ticket_id": "T-101"}, "priority": "normal"}
```

## What To Do Next
- Replace `tasks.example.json` with output from your queue system.
- Add adapters for your real channels (email/SMS/incident tools).
- Add retry/backoff and persistent state transitions.
