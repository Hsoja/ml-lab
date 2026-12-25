# Security Policy

ML Lab is a static frontend (no server, no accounts, no personal data) plus local Python models.

## Rules
- No secrets in the repo, notebooks, README or Notion. Use `.env` (git-ignored) and keep `.env.example` with empty values.
- No `eval`, no `innerHTML` with data, no external or inline scripts (fixed allow-list of local scripts, enforced by tests); strict CSP via `<meta>`. Reconsider SRI if an external script is ever added.
- All user inputs are validated (range, NaN/inf, empty).
- Data only from FRED, Bank of Canada and SEC EDGAR, over HTTPS, with citation.
- A local pre-commit hook and gitleaks (full history) run before every commit/PR.

## Reporting a vulnerability
Open a private security advisory on the GitHub repository (Security tab). Please do not post secrets or exploit details in public issues.

## Security log

Bitácora de seguridad: privada

The log is private. Report vulnerabilities through a private GitHub security advisory.
