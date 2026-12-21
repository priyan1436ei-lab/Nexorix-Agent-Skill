# Evidence-driven development
1. Inspect repository, requirements, constraints and existing tests. Record baseline and preserve changes.
2. For complex tasks propose alternatives and acceptance criteria before editing.
3. Reproduce defects with a minimal failing test. Identify root cause using logs and controlled experiments; avoid speculative patches.
4. Implement the smallest coherent change. Run targeted tests, then regression tests, lint and security checks.
5. Review diff independently for correctness, concurrency, permissions, error handling and maintainability. If specialist agents are available, assign independent review; otherwise perform a separate review pass.
6. Verify the actual user workflow. Record commands, exit codes and observed results. Do not report success based on generated code alone.
7. For deployment, verify configuration without exposing secrets, obtain required approvals, and document rollback.
