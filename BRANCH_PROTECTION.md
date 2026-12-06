# Branch Protection

Configure `main` in GitHub repository settings:

- Require a pull request before merging.
- Require approvals for protected branches.
- Require status checks to pass: `fast`, `heavy`, and `analyze`.
- Require branches to be up to date before merging.
- Block force pushes.
- Restrict deletion of `main`.
- Require CodeQL and the Python Tests workflows for every pull request.
