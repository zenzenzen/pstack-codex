---
name: pstack-verify
description: Build or execute a scoped verification recipe from a project's real commands and user paths, with evidence and cleanup. For read-only requests, produce a plan and label runtime checks not run.
---

# Verify a claim

Resolve symlinked skill paths before following references. Read the [boundaries](../../../docs/BOUNDARIES.md). Check [host capabilities](../../../docs/CAPABILITIES.md) when launch or verification depends on an uncertain tool or mode. Adapted from pstack's create/maintain-verification-skill and prove-it-works workflows; see [provenance](../../../docs/PROVENANCE.md).

Name the claim and target baseline. Read project instructions and inspect the relevant scripts before executing anything. Identify the surface, launch method, driver, observable evidence and isolation model. Reuse existing harnesses. Do not install dependencies or fix a broken app to make the verification pass unless separately authorized.

Create a compact feature-to-evidence map: user entry/action, expected result, source anchor, existing test/driver, prerequisites and coverage gap. Include alternate entry paths that materially change behavior. Keep product regressions separate from stale documentation and harness limitations; never weaken a predicate just to pass.

For each relevant check document:

1. **Launch:** exact cwd/command, data/profile isolation, readiness signal and expected file/network effects. A listening port alone does not prove the right build is usable.
2. **Doctor:** read-only identity/health check for the instance and build. Repeat after surprising behavior before further driving.
3. **Drive:** real user action through the available surface and stable handles, plus happy/error/boundary paths relevant to the claim. Mocks prove only their explicitly isolated boundary.
4. **Evidence:** record action and result, relevant side effects, command exit status, baseline identity, time, artifact path and limits. Static source inspection is not runtime proof; a successful build is not UX proof.
5. **Cleanup:** close only contexts/processes created by this run, including after failure. Preserve evidence and user data. Do not clear user saves or kill by process name.

If the request is read-only, return this recipe without executing writing commands or driving the app. If execution is authorized, run only relevant checks. Mark each PASS, FAIL, BLOCKED, NOT RUN or NOT APPLICABLE, with evidence or reason. Stop on a safety boundary or invalid precondition; report it and continue independent allowed checks. Do not repeat a failing drive without a specific supported correction.

Generated verification instructions remain a draft until launch, doctor, one mapped feature, evidence retention and cleanup have actually run. A full clean maintenance claim requires coverage of every mapped feature; narrower runs report their coverage. No independent-agent trial is implied by static validation.

Return what was verified, what failed or remains unknown, exact artifacts and the next useful check. Stop at the local report. There is no automatic ship, scheduled maintenance, PR or external notification step.
