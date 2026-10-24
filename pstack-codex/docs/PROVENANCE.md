# Provenance and license

Source repository: https://github.com/cursor/plugins

Source subdirectory: `pstack`

Pinned source revision: `9580c23696ac8d7abed0c166f2f9918800afb819`. The pinned `pstack/plugin.json` identifies version `0.15.32` and author Lauren Tan.

The containing repository is a GitHub-native fork of the entire `cursor/plugins` repository. This `pstack-codex/` directory is a selected adaptation of the pstack subdirectory, on branch `codex/pstack-adapter`. Its publication commit descends directly from the pinned upstream revision. It does not replace the original pstack or claim feature parity with the full upstream repository.

`pstack/LICENSE` is MIT, copyright (c) 2026 Lauren Tan. Its full unmodified text is retained in [LICENSE](../LICENSE) and the source snapshot. The complete recursive upstream tree at the pin contains no repository-root license/notice and no additional pstack license/notice beyond that LICENSE. The pstack manifest also declares MIT. Reuse retains the required copyright and permission notice. No endorsement or affiliation with Lauren Tan, Cursor or OpenAI is claimed.

Sixteen selected upstream text files are preserved in `upstream/` with `.txt` suffixes. They are reference data, not installed skills, plugins, agents, dependencies or runnable scripts. Their original paths, Git blob SHA-1 IDs and SHA-256 hashes appear in [upstream-lock.json](../upstream-lock.json); the offline validator checks both hashes. No upstream setup/bootstrap/install code is needed or executed by this adapter. Package metadata is informational only.

## Adaptation map

| Local file | Upstream sources relative to pstack/ | Revision |
| --- | --- | --- |
| `.agents/skills/pstack-plan/SKILL.md` | `skills/poteto-mode/playbooks/multi-phase-plan.md` | Retains verifiable units, dependencies and evidence; removes automatic prototypes, cloud worker quotas, loops and merge steps. |
| `.agents/skills/pstack-review/SKILL.md` | Investigation playbook; how, why/epistemics, interrogate/rubric/lead-judgment | Retains anchors, confidence tiers and concrete findings; uses current-agent sequential review without automatic external searches or fixes. |
| `.agents/skills/pstack-verify/SKILL.md` | create-verification-skill, maintain-verification-skill, principle-prove-it-works | Retains launch/doctor/drive/evidence/cleanup and feature coverage; allows honest read-only drafts and removes automatic repair/publication. |
| `docs/BOUNDARIES.md`, `docs/CAPABILITIES.md` | poteto-mode and setup-pstack | Replaces Cursor dispatch/model/autonomy assumptions with current capability checks and explicit user scope. |

Adapter wording, scripts and tests are new adaptations under the included MIT terms. Upstream notices remain attached to the derived workflows.

For an update, resolve a new source commit explicitly, inspect changes and licenses, update only selected snapshots and hashes, review the mapping, then run static checks and a bounded behavioral trial. A floating branch is never an invisible runtime dependency.
