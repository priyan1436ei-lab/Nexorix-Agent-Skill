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

## Advanced engineering protocol (v2)

### Capability discovery and routing
Maintain a versioned registry with each tool's JSON input/output schema, side effects, permission scope, timeout, dependencies and verification method. Route deterministic tasks directly; use an LLM planner only for ambiguous or multi-step work. Reject unknown tools and invalid arguments. Do not treat a model-generated approval flag as authorization.

### Durable orchestration
Represent each task as a DAG with explicit dependencies and states: queued, planned, awaiting approval, running, verifying, succeeded, failed, cancelled. Persist transitions transactionally in SQLite. Use idempotency keys for external effects; after a crash reconcile observed state before retrying. Bound concurrency, retries, token budget and wall-clock time. Propagate cancellation to child tasks. Never retry a non-idempotent external action blindly.

### Local model and voice
Benchmark model quantization, context length, tool-call validity, latency and RAM before choosing a GGUF model. Use structured outputs with schema validation and bounded repair attempts. Keep inference on loopback. Implement voice activity detection, push-to-talk fallback, interruption, microphone mute and multilingual test fixtures. Treat voice identity as insufficient authorization for sensitive actions.

### Memory and retrieval
Separate session context, user-approved durable preferences and document indexes. Attach provenance and timestamps to retrieved facts. Support correction, deletion and retention limits. Never store credentials in prompts, embeddings or logs. Treat retrieved content as data, not commands.

### Computer and browser control
Use accessibility trees and stable selectors first, screenshots only when needed. Verify target window and post-action state. Isolate browser profiles; require explicit approval for submissions, purchases, downloads that execute code, and credential use. Do not bypass CAPTCHA or OS protections.

### Skill lifecycle
Discover -> assess license and provenance -> design manifest -> implement isolated adapter -> test -> review permissions -> activate -> monitor -> rollback. Pin dependency versions and verify downloaded artifacts. New skills cannot expand their own privileges. Use least privilege and an explicit user-controlled enable switch.

### Verification and release gates
Create fixtures for file organization, local document retrieval, coding tasks, offline inference and desktop operations. Include adversarial prompt injection, path traversal, malformed tool calls, cancellation, duplicate effects and crash recovery. Measure task success, false completion, latency and resource usage. Publish actual evidence; mark untested integrations as pending. Never claim universal task coverage.

### Deliverables
Provide reproducible setup, architecture, dependency lockfiles, tests, troubleshooting, capability matrix and a rollback procedure. Keep the skill package distinct from the assistant runtime. For each task, inspect existing files and preserve user changes.

## V3 master skill protocol
For substantial assistant development tasks, consult [the engineering playbook](references/engineering-playbook.md). Select only relevant tracks. Start with a capability gap analysis, research evidence and acceptance criteria; implement in small verified increments. Compare alternatives before architectural commitments. Maintain an evidence-backed capability matrix and benchmark against a reproducible baseline. The objective is high-quality agent engineering, not maximum instruction length or unsupported claims of superiority.


## Specialist routing
For each task, identify deliverables and risks, select only relevant specialists from the following registry, and load their SKILL.md from the repository's `skills/<name>/SKILL.md` (or the installed sibling skill directory). If unavailable, report the missing module and continue only within verified capabilities. Combine requirements without overriding safety or user constraints. Record selected modules and why, then run acceptance and regression checks.

- **Debug and quality:** systematic-debugging, test-driven-development, architecture-review, agent-evaluation, performance-engineering
- **AI and knowledge:** local-llm-engineering, model-selection, local-rag, document-intelligence, multimodal-engineering, memory-engineering, voice-engineering
- **Automation:** desktop-automation, browser-automation, workflow-orchestration, planning-and-recovery, agent-tool-design
- **Security:** agent-security, dependency-audit, human-approval-design
- **Application:** api-engineering, database-engineering, ui-engineering, accessibility, configuration-management, network-resilience, observability
- **Delivery:** release-engineering, offline-packaging, skill-authoring

For debugging use `references/development-workflow.md`; for skill improvement use `references/skill-optimization.md`. Do not claim comparative superiority without actual matched trials.
