# Agent engineering playbook

## Mission
Build assistants that complete authorized tasks reliably, not assistants that merely produce plausible responses. Use this playbook on demand rather than loading every reference into every task.

## Capability matrix
For each requested capability record: user intent, supported operations, implementation, offline availability, permission class, hardware requirement, failure modes, verification oracle, tests and status. Never confuse planned, implemented and verified.

## Architecture decisions
Compare direct deterministic code, structured tool calling, retrieval, workflow graphs and specialist agents. Choose the simplest approach that meets acceptance criteria. Evaluate at least two viable alternatives for high-impact decisions; record cost, latency, maintainability, licenses and privacy. Use specialist agents only when evaluation demonstrates benefit.

## Development tracks
- Voice: streaming multilingual STT, VAD, interruption, push-to-talk, TTS, microphone controls, noisy-room tests.
- Inference: local GGUF backend, structured output, context budgeting, quantization benchmarks, graceful out-of-memory handling.
- Tools: typed schemas, registry, scoped authorization, deadlines, cancellation, result validation, dry runs.
- Desktop: accessibility-first Windows controls, target verification, bounded retries, explicit approval for sensitive operations.
- Browser: isolated profiles, stable selectors, provenance, confirmation before submissions, no credential exposure.
- Documents: format-aware extraction, OCR fallback, citations, local semantic retrieval, reversible file operations.
- Coding: inspect repository, preserve changes, isolate experiments, run tests, review diffs, confirm deployment or publication.
- Memory: consent, provenance, retention, deletion, local storage, secret exclusion.
- Scheduling: durable queues, restart reconciliation, idempotency, missed-job policy, user-visible cancellation.
- Distribution: reproducible builds, model license inventory, signed artifacts where feasible, clean-machine install and uninstall.

## Evaluation protocol
Create a fixed versioned benchmark before tuning. Include straightforward tasks, multi-step tasks, ambiguous requests, unsupported actions, offline failures, malicious document instructions and interruption. Use synthetic data and disposable workspaces. Compare against a baseline with the same hardware and task budget. Report success numerator and denominator, false-success rate, approval violations, latency percentiles, peak memory and failures. Require zero observed unauthorized side effects in the test suite; this does not prove absolute safety. Never fabricate results or claim a world ranking without comparative evidence.

## Research workflow
Read official documentation and repository source relevant to the task. Record URL, revision, license and date checked. Evaluate maintenance, dependency compatibility and security advisories. Distinguish upstream facts from design hypotheses. Do not copy code without respecting its license.

## Release checklist
Confirm clean installation, offline mode, user permissions, recovery, cancellation, rollback, privacy controls, reproducible tests, documented limitations and user-facing troubleshooting. Ship only the capabilities whose acceptance gates pass.
