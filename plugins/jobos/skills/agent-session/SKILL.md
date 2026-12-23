---
name: agent-session
description: Start and manage a jobOS agent session through MCP. Route the user request and follow the returned workflow; do not begin unrelated job-search activity.
---

# agent-session

Use an authenticated jobOS MCP connection and complete onboarding before starting a workflow.

Identify the agent, call `get_started`, and route the user’s request with `route_ask`. Follow the returned lane and recipe; read the named skills when needed.

Respect user prohibitions and capability checks. Do not begin a different lane or take an application or outreach action without its required authorization.

Read [the full workflow](references/workflow.md) for detailed tool steps and stop conditions. Project-specific references require the jobOS repository or authenticated Hub documentation.
