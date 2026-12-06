# pstack-codex

![pstack for Codex: Plan, review, and verify changes in Codex.](.github/branding/banner.jpg)

A small Codex adaptation of Lauren Tan's [pstack](https://github.com/cursor/plugins/tree/9580c23696ac8d7abed0c166f2f9918800afb819/pstack) for planning, investigation/review and verification. Adapter version 0.1.0; source version 0.15.32.

This directory is published on the `codex/pstack-adapter` branch of [zenzenzen/pstack-codex](https://github.com/zenzenzen/pstack-codex), a GitHub-native fork of the full `cursor/plugins` repository. The fork retains upstream repository history. The Codex implementation is isolated here; the original `pstack/` remains unchanged. See [provenance](docs/PROVENANCE.md), [changes](docs/CHANGES.md) and the retained [MIT license](LICENSE).

## Use

Open this `pstack-codex/` directory as the Codex working directory. Its three repository-local skills live in `.agents/skills/`. Starting from the monorepo root does not imply discovery of skills in this nested directory. No global installation or setup script is required; keep this directory intact because the skills link to shared documentation.

- `$pstack-plan`: create a bounded plan with observable acceptance criteria, dependencies and evidence gates. Planning does not authorize implementation.
- `$pstack-review`: investigate a question or review a named change. Findings and recommendations are the output; fixes require implementation scope.
- `$pstack-verify`: map claims to repository checks and real user paths. A read-only request produces a verification plan; an authorized execution request produces evidence.

If discovery is unavailable, ask Codex to read the relevant SKILL.md by path and follow it for the specified target. Example: “Read `.agents/skills/pstack-review/SKILL.md`. Review the verification-command contract in my project read-only and return a report. Do not run the application.” This does not install or register the skill.

Name the target, intended output and whether execution is authorized. The agent reads applicable target instructions and [boundaries](docs/BOUNDARIES.md), then checks [capabilities](docs/CAPABILITIES.md). Missing optional tools reduce coverage; they never trigger installation or invented results.

## Validate

From this directory:

```sh
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

These offline checks validate source hashes, package structure and local references. They do not prove agent behavior. See [acceptance and trial cases](docs/ACCEPTANCE.md) and [dependencies](docs/DEPENDENCIES.md).

There is no installer, runtime model client, autonomous coordinator, provider credential requirement or publish command. Publication remains a separate user-authorized action.
