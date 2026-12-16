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

## OWASP Top 10 for LLM Applications (2026)

This repository has no model, retrieval, or tool runtime. The mapping distinguishes LLM-specific non-applicability from analogous repository risks; it does not claim OWASP controls.

| OWASP risk | Applicability and evidence | Remaining gap |
|---|---|---|
| LLM01 Prompt Injection | Not applicable: no model prompt path. | Reassess if model calls are introduced. |
| LLM02 Sensitive Information Disclosure | No model/provider path; repository secrets and personal-data exposure remain covered by STRIDE information-disclosure risks. | Gitleaks workflow is configured but has not been remotely run. |
| LLM03 Excessive Agency | Not applicable: no agent or tool runtime. | Reassess before adding executable tools. |
| LLM04 Supply Chain | Analogous dependency risk is applicable; dependencies are declared and the security workflow audits the lock file and creates an SBOM. | Audit/SBOM workflow results are not yet remotely verified. |
| LLM05 Data and Model Poisoning | Not applicable: no model or training-data pipeline. | Reassess if model/data ingestion is introduced. |
| LLM06 Unbounded Consumption | No LLM consumption path; oversized algorithm or experiment inputs can still consume local resources. | No repository-wide input or CI resource budget. |
| LLM07 Misinformation | Not applicable: no generated model claims; copied problem statements and ratings can still be stale. | External facts are not automatically verified. |
| LLM08 Hidden Context Exposure | Not applicable: no model context. | Reassess if a model integration is introduced. |
| LLM09 Vector and Embedding Weaknesses | Not applicable: no retrieval or vector store. | Reassess if retrieval is introduced. |
| LLM10 Improper Output Handling | Not applicable: no model output path; tracker parsing and generated dashboard consistency are checked by repository tests and CI. | Those checks do not validate external platform data or every solution claim. |

## Operating guidance

- Treat problem statements and copied inputs as untrusted data; do not execute downloaded code.
- Keep secrets, private datasets, and personal information out of source, tests, and CI logs.
- Review workflow and dependency changes as executable code.
- Do not infer security or algorithmic correctness from a passing lint check or a tracker status alone.
