---
name: pstack-review
description: Investigate how or why a subsystem works, or review a named change for concrete defects using cited evidence. Returns findings and recommendations without auto-applying fixes.
---

# Investigate or review

Resolve symlinked skill paths before following references. Read the [boundaries](../../../docs/BOUNDARIES.md). Check [host capabilities](../../../docs/CAPABILITIES.md) only if a needed tool or mode is uncertain. Adapted from pstack's investigation, how, why and interrogate workflows; see [provenance](../../../docs/PROVENANCE.md).

State the question or intended behavior and scope the evidence. For a review, resolve the user's base and candidate; do not assume main or a committed HEAD. Inspect staged and unstaged changes separately when relevant. If history is missing, review named current files and state that change attribution is unavailable.

Trace the implementation through callers, data boundaries, state transitions and tests. For a why question, distinguish implementation from documented motivation; code alone cannot establish author intent. Prefer source and project documents. Consult external read-only sources only when relevant and authorized. Do not search team chat or tickets as part of this adapter.

Use these evidence tiers: direct (explicit source), supported (converging indirect evidence), inferred (your interpretation), speculative (one competing hypothesis), unknown (searched but unresolved). Cite file/line, revision, command output or a read source URL for material claims. Document missing evidence without inventing a search.

Review correctness, root causes, boundary handling, state/concurrency, verification and complexity where relevant. Trace a reachable trigger and its consequence for every actionable defect. A preference or hypothetical null without a viable call path is not a bug. Do not remove compatibility behavior solely because it looks old; establish its consumers first.

Perform focused passes sequentially in the current agent. They are not independent reviewer or multi-model evidence. Consolidate findings into Act on, Consider, Noted and Dismissed only as needed. Include severity, source location, trigger, impact, evidence/confidence and a suggested validation for actionable findings. Recheck apparent defects against surrounding context.

Return the answer or verdict first, then supporting findings, coverage and gaps. No findings means no demonstrated defects in the inspected scope, not proof of correctness. Do not modify the target, post comments, open tickets, create PRs or apply fixes.
