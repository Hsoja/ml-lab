# Notion log (mirror)

Mirror of the Notion bitácora: https://app.notion.com/p/43148bc739968113a08aed644edb3df4
Rule: if it is not in Notion, it does not count as done. Never put secrets here.

## 2026-12-09 — Fase 0 (setup)
- Hecho: repo local (main) con la estructura de la sección 4 del Manual, README, SECURITY, LICENSE, .gitignore, .env.example, docs/, hook pre-commit local.
- No verificado: gitleaks, bandit, pip-audit (no instalados); creación del repo en GitHub (gh no instalado).
- Pendiente: cierre de Fase 0 ("aprobado Fase 0 cerrada").

## 2026-12-09 — Fase 1 (Neurona), rama feat/phase-1-neuron
- Hecho: models/neuron.py, 21 tests en verde (z=1.35, p=0.794; piernas 0.9 → 0.250), neuron.html/js, index mínimo, CSP por <meta>, docs/temario.md.
- Verificado: gitleaks historial (2 commits) y árbol versionado sin fugas; render en Chrome headless = 79 % "Ir al gym" sin errores de CSP.
- Bug: test de CSP fallaba con páginas vacías de fases futuras → ahora las salta.
- No verificado: móvil real (captura headless recortada), pip-audit, cabeceras HSTS/nosniff (GitHub Pages no las envía), SECURITY_REPORT.md no creado.
- Checklist 27 (MODO A): SÍ 8 · NO 1 · NO VERIFICADO 3 · N/A 15.
