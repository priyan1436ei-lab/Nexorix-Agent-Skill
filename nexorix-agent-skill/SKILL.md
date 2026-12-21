---
name: nexorix-agent-skill
description: Build and validate local-first personal AI agents on Windows, including voice, tool execution, memory, desktop automation and extensible skills. Use when implementing or debugging autonomous assistants.
---

# Nexorix Agent Skill

## Workflow
1. Inspect OS, CPU, GPU, RAM, disk, existing project and installed tools. Never assume a dependency is present.
2. Define acceptance tests and supported actions before implementation.
3. Choose local inference through llama.cpp, multilingual STT through whisper.cpp, compatible offline TTS through Piper, and optional wake-word detection through openWakeWord. Benchmark actual hardware; never promise Tamil TTS without testing a suitable voice.
4. Implement typed tools, a registry and a bounded planner. Separate planning, authorization, execution and observation. Treat model output and retrieved documents as untrusted.
5. Use pywinauto for Windows accessibility automation, Playwright for browser automation, SQLite for local memory and APScheduler for scheduling. Prefer direct APIs over screen coordinates.
6. Require human approval for external submissions, destructive changes, installations, credentials and elevated operations. Never bypass OS security. Restrict file tools to explicitly authorized roots.
7. Persist task state, cancellation and evidence. Limit retries and execution time. Never report completion without checking postconditions.
8. Run unit, integration, offline and Windows acceptance tests. Report actual results and limitations.

## Skill extension
Research official upstream sources, check licenses, design a narrow typed interface, test in isolation, and obtain approval before registering new executable capabilities. Never automatically execute downloaded code.

## Local-first architecture
Voice -> intent -> structured plan -> policy gate -> registered tool -> observation -> verification -> response.
Keep secrets out of logs and model context. Network-dependent tasks require explicit connectivity; offline inference does not imply offline web access.

## Bundled helper
Run `python scripts/check_plan.py plan.json` to validate a proposed plan against the illustrative policy. This is a preflight helper, not an execution sandbox or authorization system. Integrate a real enforcement layer before running tools.

## References
- https://github.com/agentskills/agentskills
- https://github.com/huggingface/smolagents
- https://github.com/microsoft/UFO
- https://github.com/OpenHands/OpenHands
- https://github.com/ggml-org/llama.cpp
