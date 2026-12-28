# repoguard-demo

A small order service. It is the target repo for [RepoGuard](https://github.com/junesdream/repoguard),
an AI agent that reviews pull requests.

The app is kept small on purpose. What matters are the team rules RepoGuard checks:

- [CONTRIBUTING.md](CONTRIBUTING.md): rules for all contributors
- [AGENTS.md](AGENTS.md): extra rules for AI coding agents

> Demo only. "PayFake" is an invented payment provider. Some pull requests in this repo contain
> security bugs on purpose. Do not merge or deploy them.

## Setup

```bash
uv sync
uv run pytest
```
