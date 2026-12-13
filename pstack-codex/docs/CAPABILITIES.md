# Codex capability adapter

Tool names below were exposed in the authoring session on 2026-10-24 UTC; they are examples to check, not universal Codex API promises. Discover the current callable tools and inspect their schemas before use. A skill adds workflow instructions, not permissions or a tool implementation.

At workflow start record: target root; allowed writes; network restrictions; required capabilities; available tools; unavailable capabilities; chosen fallback; evidence limitations. A capability can be present but outside this task's authorization.

| Upstream Cursor assumption | Codex mapping when actually available | Fallback / boundary |
| --- | --- | --- |
| Read, Grep, Glob, Shell | `functions.exec` with `tools.exec_command`; use scoped `rg`, file reads and local Git | Use a provided read-only file tool; if no reader, request the specific evidence and label blocked. Never broad-search transcript stores. |
| Write/Edit | `tools.apply_patch` or allowed file tools | Write only requested artifacts in allowed roots; otherwise return the artifact in chat. |
| TodoWrite / plan state | A current plan tool if exposed, otherwise a concise Markdown checklist | Do not assume a plan tool or write a host config. |
| AskQuestion | `functions.request_user_input_async` if exposed, or normal chat | Ask only for consequential unknown choices; no optional answer is authorization for a gated action. |
| Task / poteto-agent / model-role defaults | Current agent performs scoped sequential passes | No external agents in v0.1. Never claim independent reviewers or model diversity. |
| Cursor MCP discovery / mcps directory | Session tool inventory and descriptions; in this host `ALL_TOOLS` exposes metadata | Do not enumerate private app internals, install MCPs, or assume every exposed connector is relevant or authorized. |
| cursor-team-kit control-ui / control-cli | Existing project Playwright harness; available `mcp__cua_repl` browser tools; shell/PTTY tools as appropriate | Check harness side effects and runtime availability first. No browser means source-only report or a manual recipe, never live PASS. Do not use the user's saved browser profile for destructive tests. |
| Git / gh / Origin always available | Inspect local `git` availability and repository state; use connected GitHub reads only when relevant and authorized | No Git/history means file hashes and explicit evidence gaps. No provider CLI installation. |
| create-skill / Cursor paths | Codex `SKILL.md` with name/description under `.agents/skills/` | Explicit file-path invocation if discovery unavailable. No `~/.cursor` rules or global installation. |
| /loop, cloud VMs, swarm, bootstrap, ship | No mapping in this initial adapter | Stop at local report. Scheduling, external agents and publishing are not implicit follow-ups. |
| Agent-store/transcript recall | Current conversation and explicitly supplied project documents | No private transcript/session-store access. |

Browser and filesystem tools may require host approval. Do not downgrade permissions or switch channels to evade a denial. A read-only plan can always describe the unexecuted path.

## Astra 6.2 and 6.3

The adapter runs inside either model's current Codex session; it has no model client or default to update. Use the live session's supported tools and normal effort. Astra 6.3 [Persistent mode](https://learn.chatgpt.com/docs/long-running-work) is optional host configuration, not an adapter requirement and not available merely because Astra 6.3 is listed. Do not switch models, request persistent reasoning, or substitute a fallback inside a pstack workflow; if a user-specified surface or mode is absent, disclose the limitation. Preserve scope, current-candidate evidence and the local-only stop point in every mode.

Official references checked during authoring: [Build skills](https://learn.chatgpt.com/docs/build-skills) describes repository `.agents/skills` discovery and required metadata; [Agent approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security) separates sandbox controls from approval policy. Installed host capabilities and permissions remain authoritative for execution.
