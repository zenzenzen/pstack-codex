# Dependencies

| Dependency | Purpose | Fallback / limit |
| --- | --- | --- |
| Codex or compatible skill-reading session | Read three workflow skills | Explicit path invocation if automatic discovery is unavailable. |
| Approved file reading/search | Inspect requested source and evidence | Shell + rg or another available reader. No reader means blocked evidence. |
| Python 3 standard library | Optional local validator and tests | No pip packages or model SDKs. |
| Git | Optional source history and baselines | Missing history uses file snapshots and explicit gaps. |
| Existing browser/PTY/project harness | Optional live verification when authorized | Missing capability leaves live coverage NOT RUN. No auto-install. |

No credentials, provider accounts, API keys, new MCP servers, global skills or third-party executable dependencies are required. No Codex API client is implemented. Upstream source retrieval is an authoring concern; runtime validation is offline.

Upstream assumptions deliberately omitted from execution: Cursor Task/poteto-agent/rules/model-role configuration; cursor-team-kit control-ui/control-cli/deslop; cloud workers; loop/orchestration; gh/Origin; category-specific MCP services. The preserved upstream tools package declares commander 14.0.0 and floating bun-types/typescript, with Bun/TypeScript scripts. Its snapshot is inventory only, not an install manifest.

Current host tool schemas and task authorization control access. Exposed collaboration or connector tools do not authorize delegation, external data transfer or publication.
