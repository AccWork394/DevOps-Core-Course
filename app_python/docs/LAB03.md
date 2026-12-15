@'
# Lab 3 — Continuous Integration with GitHub Actions

## Task 1 — Unit Tests with pytest

### 1.1 Runner Choice (`pytest` vs `unittest`)
`pytest 9.2.0` was chosen over Python's standard-library `unittest` because lightweight fixture injection (`@pytest.fixture`) and plain `assert` statements remove class boilerplate and produce clearer diffs when response shapes change. Paired with `pytest-cov` and `ruff`, it provides fast, consistent verification locally and in CI.

### 1.2–1.4 Local Test & Lint Execution
- `app_python/requirements-dev.txt` pins `pytest==9.2.0`, `pytest-cov==7.1.0`, and `ruff==0.17.7`.
- `pytest -q --strict-markers` 

output:                                                       [100%]
3 passed in 0.70s
ruff check . output:

All checks passed!
1.5 Test Behaviours Locked In
test_index_endpoint: Verifies GET / returns HTTP 200 JSON containing all five required top-level keys (service, system, runtime, request, endpoints) and valid field types/values rather than relying on import checks alone.

test_health_endpoint: Verifies GET /health returns HTTP 200 JSON with status == "healthy", a timestamp, and an integer uptime_seconds field.

test_not_found_returns_json: Verifies requests to an unknown route (/nonexistent-route) return HTTP 404 as structured JSON (error, status, path) rather than an HTML error page, confirming the custom error handler is active.

Task 2 — Test & Lint in CI
Workflow File: .github/workflows/python-ci.yml

Pull Request: #1 (AccWork394:lab03 -> master, https://github.com/AccWork394/DevOps-Core-Course/pull/1)

Green Workflow Run: 49497223065 (pull_request, completed success — https://github.com/AccWork394/DevOps-Core-Course/actions/runs/49497223065)

Jobs on Run 49497223065: test (3.13) (152378204838, 31s, success), test (3.12) (152378205190, 26s, success), docker (152378525387)

Path Filter Rationale: Triggering on app_python/** and .github/workflows/python-ci.yml runs CI on Python code, test, dependency, and workflow changes while avoiding unnecessary runs for unrelated edits.

Cache Timing (Cold vs. Warm): TODO: Record cold-cache vs. warm-cache install/setup duration from Actions logs (gh run view 49497223065 --job=152378204838 --log or 152378205190)

Task 3 — Build & Publish to GHCR
Tagging Strategy Justification: Publishing git-<sha> (type=sha,prefix=git-) alongside latest on the default branch (type=raw,value=latest,enable=...) provides an immutable, traceable image tag per commit for reproducible rollouts and troubleshooting while keeping latest as a convenience pointer on the primary branch.

Docker Job ID (PR Run 49497223065): 152378525387 (and verify the post-merge push run on master for image publication)

GHCR Package URL: ghcr.io/accwork394/devops-info-service (TODO: Add package screenshot or post-merge push run link once merged to master)

Produced Tags: TODO: Paste exact tag list from docker/metadata-action step logs after merging to master

Task 4 — Trivy Vulnerability Gate
Trivy Step Output (Green Run 49497223065): TODO: Paste Trivy step output showing 0 HIGH/CRITICAL findings from job 152378204838 or 152378205190

Dependency Bumps (requirements.txt): None required (0 HIGH/CRITICAL findings blocked the build).

Master Branch Protection (PUT /repos/AccWork394/DevOps-Core-Course/branches/master/protection): Verified active (HTTP 200) with required_status_checks.strict: true, required status check contexts ["test", "docker"], enforce_admins: true, allow_force_pushes: false, and allow_deletions: false (TODO: Add screenshot if required by grading rubric).

Severity Threshold (HIGH,CRITICAL): Blocking on HIGH and CRITICAL prevents severe, exploitable vulnerabilities from reaching published images while avoiding noise from lower-severity findings on routine commits.

ignore-unfixed: true Trade-off: Setting ignore-unfixed: true avoids blocking merges on vulnerabilities with no upstream fix yet, while leaving unpatched advisories visible until maintainers release a patch.
'@ | Set-Content -Path "app_python\docs\LAB03.md" -Encoding utf8

### Stage, Commit, and Push `LAB03.md` to `lab03`

Stage only `app_python/docs/LAB03.md` (and `.gitignore` if you want `.env` ignored in the repo), leaving `Github Token.txt` unstaged:

git add -f app_python/docs/LAB03.md .gitignore
git diff --cached --name-only
git commit -m "docs(lab3): record CI run 49497223065 and master branch protection"
git push