# Threat Model

**Scope:** the public learning repository, its Python solutions and tests, tracker-generated artifacts, dependencies, and GitHub Actions. This is a lightweight STRIDE review, not a security certification.

## Assets and boundaries

- Source code, study notes, tracker evidence, and generated dashboard.
- Repository integrity and the CI workflow's ability to execute contributed code.
- Trust boundaries: external problem/platform content to repository files; contributor changes to CI; algorithm inputs to local functions.

## STRIDE review

| Threat | Scenario | Existing controls and evidence | Remaining gap |
|---|---|---|---|
| Spoofing | A compromised contributor account submits malicious source or workflow changes. | GitHub authenticates contributors; CI tests repository changes. These controls are outside the algorithm code. | Repository-side identity assurance and branch-protection settings are not established by this document. |
| Tampering | A solution, test, tracker entry, or dashboard is altered to misrepresent correctness or progress. | CI runs tests and checks generated dashboard/tracker consistency; the README defines evidence needed for `Solved`. | Tests do not independently prove every solution or verify external judge results. |
| Repudiation | A progress claim cannot be tied to the work that produced it. | Tracker evidence and Git history provide a review trail. | Tracker entries are maintained by contributors and are not an independent attestation. |
| Information disclosure | A secret, personal dataset, or private account data is committed to a public repository. | `.gitignore` excludes common local data and credential files. | Ignore rules are not secret detection; review changes and never commit sensitive data. |
| Denial of service | An unexpectedly large or adversarial input makes a solution or stress test consume excessive CI time or memory. | Individual tests and workflows provide bounded examples. | There is no repository-wide resource budget or universal adversarial-input guarantee. |
| Elevation of privilege | A workflow change grants a job broader GitHub permissions than its task needs. | Workflow permissions and third-party actions are visible for review in `.github/workflows/`. | Review permissions whenever workflow code changes; repository settings and enforcement are not verified here. |

## Operating guidance

- Treat problem statements and copied inputs as untrusted data; do not execute downloaded code.
- Keep secrets, private datasets, and personal information out of source, tests, and CI logs.
- Review workflow and dependency changes as executable code.
- Do not infer security or algorithmic correctness from a passing lint check or a tracker status alone.
