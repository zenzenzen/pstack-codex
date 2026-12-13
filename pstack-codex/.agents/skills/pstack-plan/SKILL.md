---
name: pstack-plan
description: Plan a bounded software change with dependencies, observable acceptance criteria and evidence gates. Use for a requested plan; planning alone does not authorize implementation.
---

# Plan a change

Resolve symlinked skill paths before following references. Read the [boundaries](../../../docs/BOUNDARIES.md). Check [host capabilities](../../../docs/CAPABILITIES.md) only if a needed tool or mode is uncertain. Adapted from pstack's multi-phase-plan playbook; see [provenance](../../../docs/PROVENANCE.md).

Establish the target, user outcome, non-goals, applicable instructions and current baseline. Inspect only relevant source, package commands and tests. Preserve dirty state; record a commit if it exists, otherwise a file-hash snapshot. Resolve factual questions by reading available evidence. A planning request does not authorize building a prototype.

For a small change, write a compact plan. For multiple steps, order independently verifiable units and name dependencies. Each unit contains:

- Intended observable result, file boundaries and preserved behavior.
- The smallest proposed change and a concrete acceptance predicate.
- Verification command or interaction, prerequisites, expected side effects, evidence location and cleanup owner.
- Applicable static, runtime and performance checks. Mark a check not applicable only with a reason tied to the change; unavailable required evidence remains blocked.
- Any decision or publication gate; identify what evidence makes the decision reviewable.

For performance claims, compare the same workload and metric at baseline and candidate. Do not invent budgets or ratios across unlike scenarios. For an interaction change, plan screenshots of the action and result and human review where requested. Use existing harnesses before proposing new infrastructure.

State alternatives and unresolved risks only where they affect the choice. Label facts, inferences and unknowns. Do not require arbitrary reviewer counts, cloud machines or unavailable models.

Return the plan, baseline, acceptance criteria, dependencies, verification coverage and open decisions. Unexecuted checks stay unexecuted. Stop after the requested plan; execution and publication require their own scope.
