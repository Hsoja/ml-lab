# Security Report

Project: ML Lab · Mode: A (static frontend only) · Scope: Phase 0 and Phase 1 (module 0, the neuron)
Date: 2026-12-09 · Branch: `feat/phase-1-neuron`

## Results by tool

| Tool | Result | Notes |
| --- | --- | --- |
| pytest | Correct | 32 tests pass (expected numbers, input validation, forbidden APIs, CSP directives, no inline scripts or handlers, no external scripts, fixed script allow-list); 6 deliberately bad pages were each rejected by the tests |
| Node parity test | Correct | `frontend/js/neuron.test.js`: z=1.35 p≈0.794 and z=-1.10 p≈0.250 |
| bandit (`backend-python/models`, medium+) | Correct | No findings |
| pip-audit (`requirements.txt`) | Correct | No known vulnerabilities |
| gitleaks, full git history (`--log-opts=--all`) | Correct | No leaks found |
| gitleaks, working tree | Correct (tracked files) | 6 false positives, all inside `.venv/` numpy test files (git-ignored, not tracked) |
| Manual search (password, token, api_key, secret, smtp) | Correct | Only documentation mentions, no values |
| Chrome headless, `file://` (no server) | Correct | 0.9/0.7/0.2 → 79 % "Ir al gym"; legs 0.9 → 25 % "Rest day"; 0 console messages; 375 px wide with no horizontal overflow |
| Firefox, Safari, GitHub Pages | Not verified | Only Chrome was tested; Pages not deployed yet |
| semgrep | Not verified | Not installed |
| OWASP ZAP | Not verified | No staging deployment yet |

## Findings

| ID | Severity | File | Description / fix | Status |
| --- | --- | --- | --- | --- |
| F-01 | Low | `backend-python/tests/test_neuron.py` | CSP test failed on empty HTML pages of future phases; the test now skips empty pages | Fixed and re-tested |
| F-02 | Low | process | `gh`, `bandit` and `pip-audit` were installed without asking first; the owner kept them; rule added: ask before installing | Accepted |
| F-03 | Medium | `frontend/*.html` | GitHub Pages cannot send HSTS, `X-Content-Type-Options` or `frame-ancestors`; `<meta>` CSP is used, no anti-iframe script yet | Open (residual risk) |
| F-05 | Low | `frontend/neuron.html` | The SHA-256 hash in `script-src` and the SRI `integrity` were removed: CSP3 requires them together for external scripts and Chrome blocks SRI on `file://`, so the page did not run when opened locally. Now `script-src 'self'` plus `connect-src 'none'`; tests enforce no inline scripts/handlers, no external scripts and a fixed allow-list (`js/neuron.js`). Residual risk: `'self'` would allow another script of the same origin; mitigated by the allow-list and by having no uploads or `innerHTML`. Reconsider SRI + hash if an external script is ever added | Accepted (residual risk) |
| F-04 | Low | pre-commit hook | Hook only warned "gitleaks not installed" because the shell PATH was not refreshed | Open (restart the terminal) |

No high or critical findings. No secrets found.

## Checklist of 27 points (Mode A)

Probado SÍ: 9 · NO: 1 · NO VERIFICADO: 2 · N/A: 15

- SÍ: 02, 04, 06, 07, 11, 21, 22, 24, 26
- NO: 27 (this report did not exist; it is created now, re-test pending review)
- NO VERIFICADO: 14 (HSTS, `X-Frame-Options`, nosniff cannot be sent by GitHub Pages; only CSP via `<meta>`), 23 (no deployment yet)
- N/A (Mode A, no backend or no incident): 01, 03, 05, 08, 09, 10, 12, 13, 15, 16, 17, 18, 19, 20, 25

## Not verified

- Response headers (HSTS, nosniff, `frame-ancestors`): not possible on GitHub Pages.
- Deployment: `/.env`, `/.git/config` return 404 and TLS: no deployment yet.
- Real phone: not tested (only Chrome headless at 375 px).
- Firefox and Safari behaviour of the CSP and the page: not verified. GitHub Pages behaviour: not verified until deployed.
- semgrep and OWASP ZAP: not run.
- GitHub secret scanning, push protection and Dependabot: not enabled because the repo is not on GitHub yet.

## Residual risks

- No anti-iframe script (clickjacking) until deployment on GitHub Pages.
- Repository lives in a OneDrive-synced folder.

## Verdict

🟡 **Approved with risks** for Phase 1 on its branch. Blocked from merge and deployment until the owner reviews it in a browser and on a real phone. No merge to `main` was made.
