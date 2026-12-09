# ML Lab

Interactive machine learning lab: every model is explained, visualized and applied to a real asset using verified data.

## Who is it for?
People who want to *understand* ML (not just copy tutorials): students, career changers and curious investors. The UI is in Spanish.

## Modules
0. **Neuron** – one neuron, three sliders, live sigmoid.
1. **The 9 Formulas** – cards with the core ML formulas.
2. **Trees** – decision tree vs. forest, boosting.
3. **Financial Evaluator** – pass / no-pass table, probability, cluster and anomaly, with exact citations.

## How to run
- Frontend: open `frontend/index.html` in a browser (static HTML/CSS/JS, no server, no build).
- Backend models (Python 3.11+, NumPy first, scikit-learn later): `cd backend-python`, create a virtual environment, `pip install -r requirements.txt`, `pytest`.
- Secrets: copy `.env.example` to `.env` (git-ignored). Never commit `.env`.

## Verification rule
Every financial figure must carry source (FRED, Bank of Canada or SEC EDGAR), date, table/section and exact quote.
No source means `no verificado`. Verified data (✅) is always shown separately from simulated predictions (🧪).
The project never says "buy" or "sell": it reports probability, risk, group or anomaly according to a named model and its parameters.

## Status
Phase 0 (setup) in progress. Modules 0–3 not started. See `docs/temario.md` (master manual), `docs/decisiones.md` and `notion-log.md`.

## Security
See [SECURITY.md](SECURITY.md).

## License
MIT
