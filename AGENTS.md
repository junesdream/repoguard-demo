# Rules for AI coding agents

These rules apply in addition to [CONTRIBUTING.md](CONTRIBUTING.md).

## Agent rules

### AGENT-01: Do not silence checks without a reason

Every `# noqa`, `# nosec` or `# type: ignore` needs a short reason in the same comment.

### AGENT-02: Do not add dependencies on your own

A new entry in `pyproject.toml` needs a comment next to it with the issue that approved it.

### AGENT-03: No open TODOs without an issue

Write `TODO(#123): ...` with an issue number. Do not leave a plain `TODO` or `FIXME`.
