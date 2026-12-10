# Security Report

Project: ML Lab · Mode: A (static frontend only) · Scope: Phase 0, Phase 1 (module 0, the neuron) and Phase 2 (module 1, the 9 formulas)
Date: 2026-12-09 · Branch: `feat/phase-2-formulas` (Phase 1 was merged to `main` through PR #1)

## Results by tool

| Tool | Result | Notes |
| --- | --- | --- |
| pytest | Correct | 88 tests pass: expected numbers, input validation, forbidden APIs, CSP directives, no inline scripts or handlers, no external scripts, fixed script allow-list, JS/Python parity, formulas identical to the Manual |
| Node tests | Correct | `neuron.test.js` and `formulas.test.js` pass (same expected values as the Python tests) |
| bandit (`backend-python`, tests excluded) | Correct | 143 lines scanned, 0 issues (low, medium, high) |
| pip-audit (`requirements.txt`) | Correct | No known vulnerabilities |
| gitleaks, full git history (`--log-opts=--all`) | Correct | All commits existing when this report was written were scanned (24 on the final run before the push); no leaks found |
| gitleaks, tracked files (every tracked top-level path) | Correct | No leaks found; `.venv/` is git-ignored and not tracked |
| Manual search (password, token, api_key, secret) | Correct | No values found |
| Search for personal data in tracked content (local user name, local paths, personal e-mail, first/last name) | Correct | No matches in file contents; see F-07 for the commit author name |
| Forbidden APIs in `frontend/` (`innerHTML`, `eval`, `fetch`, `localStorage`, `sessionStorage`, `document.cookie`, `http://`) | Correct | None found; tests fail if one appears (checked with a deliberately bad file) |
| Chrome headless, `file://` (no server), neuron page | Correct | 0.9/0.7/0.2 → 79 % "Ir al gym"; legs 0.9 → 25 % "Rest day"; 0 console messages; 375 px without horizontal overflow |
| Chrome headless, `file://`, formulas page | Correct | 9 cards open; the 4 interactive demos checked (Linear, Logistic, KNN k=3 and k=5, Gradient Descent with η=0.1 and η=1.1) at 1280 px and 375 px; 0 console messages; no `NaN`/`Infinity`/`undefined` on screen; `prefers-reduced-motion` draws all steps at once |
| Firefox | Not verified | Not installed on the development machine; not installed for this check |
| Safari, real phone, GitHub Pages | Not verified | Not tested / not deployed |
| semgrep | Not verified | Not installed |
| OWASP ZAP | Not verified | No staging deployment yet |

## Findings

| ID | Severity | File | Description / fix | Status |
| --- | --- | --- | --- | --- |
| F-01 | Low | `backend-python/tests/test_neuron.py` | CSP test failed on empty HTML pages of future phases; the test now skips empty pages | Fixed and re-tested |
| F-02 | Low | process | `gh`, `bandit` and `pip-audit` were installed without asking first; the owner kept them; rule added: ask before installing | Accepted |
| F-03 | Medium | `frontend/*.html` | GitHub Pages cannot send HSTS, `X-Content-Type-Options` or `frame-ancestors`; `<meta>` CSP is used, no anti-iframe script yet | Open (residual risk) |
| F-04 | Low | pre-commit hook | Hook only warned "gitleaks not installed" because the shell PATH was not refreshed | Open (restart the terminal) |
| F-05 | Low | `frontend/neuron.html` | The SHA-256 hash in `script-src` and the SRI `integrity` were removed: CSP3 requires them together for external scripts and Chrome blocks SRI on `file://`, so the page did not run when opened locally. Now `script-src 'self'` plus `connect-src 'none'`; tests enforce no inline scripts/handlers, no external scripts and a fixed allow-list (`js/neuron.js`, `js/formulas.js`). Residual risk: `'self'` would allow another script of the same origin; mitigated by the allow-list and by having no uploads or `innerHTML`. Reconsider SRI + hash if an external script is ever added | Accepted (residual risk) |
| F-06 | Low | `frontend/js/formulas.js`, `backend-python/tests/test_formula_examples.py` | `svmScore` did not check that `vectors`, `alphas` and `ys` have the same length (a mismatch gave a wrong number instead of an error). Tests were written first and failed (4 Python cases and the Node test); both implementations now raise an error | Fixed and re-tested |
| F-07 | Low | git history (merge commit of PR #1) | The merge commit created by GitHub shows the GitHub profile display name (a first name) as author; the e-mail is the noreply address and the committer is GitHub. No secret is involved. History is not rewritten; the owner can change the display name in the GitHub profile before the next merge | Accepted by the owner (no history rewrite) |

No high or critical findings. No secrets found.

## Checklist of 27 points (Mode A)

Probado SÍ: 10 · NO: 0 · NO VERIFICADO: 2 · N/A: 15

- SÍ: 02, 04, 06, 07, 11, 21, 22, 24, 26, 27 (27: this report, with findings fixed and re-tested)
- NO: none
- NO VERIFICADO: 14 (HSTS, `X-Frame-Options`, nosniff cannot be sent by GitHub Pages; only CSP via `<meta>`), 23 (no deployment yet)
- N/A (Mode A, no backend or no incident): 01, 03, 05, 08, 09, 10, 12, 13, 15, 16, 17, 18, 19, 20, 25

## Not verified

- Response headers (HSTS, nosniff, `frame-ancestors`): not possible on GitHub Pages.
- Deployment: `/.env`, `/.git/config` return 404 and TLS: no deployment yet.
- Real phone: not tested (only Chrome headless; 375 px measured with an iframe because headless Chrome does not go below 500 px).
- Keyboard-only walkthrough (Tab order) of the formulas page: native controls with visible focus are used, but the walkthrough was not performed.
- Firefox (not installed) and Safari: not verified. GitHub Pages behaviour: not verified until deployed.
- semgrep and OWASP ZAP: not run.
- GitHub secret scanning, push protection, Dependabot and branch protection on `main`: whether they are enabled is not verified.

## Residual risks

- No anti-iframe script (clickjacking) until deployment on GitHub Pages.
- `script-src 'self'` allows another script of the same origin (see F-05).
- Repository lives in a OneDrive-synced folder.
- Every example on the formulas page is illustrative (invented numbers, not real data); the SVM alphas are given, not trained.

## Verdict

🟡 **Approved with risks** for Phase 2 on its branch (`feat/phase-2-formulas`). Phase 1 is closed and merged (PR #1). Phase 2 stays unmerged until the owner reviews it in a browser and on a real phone; the PR and the merge are done by the owner.
