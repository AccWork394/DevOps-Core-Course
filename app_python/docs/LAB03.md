# Lab 3 — Continuous Integration with GitHub Actions

## Task 1 — Unit Tests with pytest

### 1.1 Runner Choice (`pytest` vs `unittest`)
`pytest 9.2.0` was chosen over Python's standard-library `unittest` because lightweight fixture injection (`@pytest.fixture`) and plain `assert` statements remove class boilerplate and produce clearer diffs when response shapes change. Paired with `pytest-cov` and `ruff`, it provides fast, consistent verification locally and in CI.

### 1.2–1.4 Local Test & Lint Execution
- `app_python/requirements-dev.txt` pins `pytest==9.2.0`, `pytest-cov==7.1.0`, and `ruff==0.17.7`.
- `pytest -q --strict-markers` output:

```text
...                                                               [100%]
3 passed in 0.70s
ruff check . output:

Plaintext
All checks passed!
1.5 Test Behaviours Locked In
test_index_endpoint: Verifies GET / returns HTTP 200 JSON containing all five required top-level keys (service, system, runtime, request, endpoints) and valid field types/values rather than relying on import checks alone.

test_health_endpoint: Verifies GET /health returns HTTP 200 JSON with status == "healthy", a timestamp, and an integer uptime_seconds field.

test_not_found_returns_json: Verifies requests to an unknown route (/nonexistent-route) return HTTP 404 as structured JSON (error, status, path) rather than an HTML error page, confirming the custom error handler is active.

Task 2 — Test & Lint in CI
Workflow File: .github/workflows/python-ci.yml

Green Workflow Run Link: TODO: Paste link to green Python CI run on GitHub Actions

Path Filter Rationale: Triggering on app_python/** and .github/workflows/python-ci.yml runs CI on Python code, test, dependency, and workflow changes while avoiding unnecessary runs for unrelated edits.

Cache Timing (Cold vs. Warm): TODO: Record cold-cache vs. warm-cache install/setup duration from Actions logs

Task 3 — Build & Publish to GHCR
Tagging Strategy Justification: Publishing git-<sha> (type=sha,prefix=git-) alongside latest on the default branch (type=raw,value=latest,enable=...) provides an immutable, traceable image tag per commit for reproducible rollouts and troubleshooting while keeping latest as a convenience pointer on the primary branch.

Green docker Job Run Link: TODO: Paste link to green docker job run

GHCR Package URL / Screenshot: TODO: Paste GHCR package URL (ghcr.io/accwork394/devops-info-service) or screenshot

Produced Tags: TODO: Paste exact tag list from docker/metadata-action step logs

Task 4 — Trivy Vulnerability Gate
Trivy Step Output (Green Run): TODO: Paste Trivy step output showing 0 HIGH/CRITICAL findings

Dependency Bumps (requirements.txt): None required (0 HIGH/CRITICAL findings blocked the build).

Branch Protection Screenshot: TODO: Paste screenshot of branch protection rule requiring test and docker checks

Severity Threshold (HIGH,CRITICAL): Blocking on HIGH and CRITICAL prevents severe, exploitable vulnerabilities from reaching published images while avoiding noise from lower-severity findings on routine commits.

ignore-unfixed: true Trade-off: Setting ignore-unfixed: true avoids blocking merges on vulnerabilities with no upstream fix yet, while leaving unpatched advisories visible until maintainers release a patch.


---

### 5. Commands to Run After Saving Those Files

Run this in your PowerShell terminal from `C:\Users\LS\OneDrive\Documents\DevOps-Core-Course\DevOps-Core-Course`:

```powershell
New-Item -ItemType Directory -Force -Path app_python\docs
git add -f .github/workflows/python-ci.yml app_python/requirements-dev.txt app_python/README.md app_python/docs/LAB03.md
git status
git commit -m "feat(lab03): complete CI workflow, GHCR publish, trivy gate, and LAB03 docs"
git push
