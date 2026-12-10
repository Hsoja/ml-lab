# Decisiones

| Fecha | Decisión | Por qué |
| --- | --- | --- |
| 2026-12-09 | MODO A (solo frontend estático) hasta la Fase 3 | Sin servidor: menos superficie de ataque |
| 2026-12-09 | Estructura exacta del Manual (sección 4); .gitkeep solo en frontend/assets | Git no guarda carpetas vacías |
| 2026-12-09 | NumPy antes que scikit-learn | Entender y probar cada modelo a mano primero |
| 2026-12-09 | Commits con correo noreply de GitHub, autor Hsoja | Privacidad |
| 2026-12-09 | Sin .github/ (CI) todavía | Carpeta fuera de la estructura oficial; requiere OK |
| 2026-12-09 | Fase 2: Neural Network con tipo propio ("red neuronal"); 5 tarjetas sin slider son estáticas | El Manual solo lista 4 tipos y no ubica a Neural Network; las tarjetas interactivas son 4 |
| 2026-12-09 | Fase 2: cada ejemplo numérico estático se verifica con un test o script, no solo a mano | Calidad: todo número mostrado debe poder replicarse |
| 2026-12-09 | Fase 2: fórmulas copiadas exactas de la sección 2 del Manual; gráfico de descenso de gradiente en SVG propio y con prefers-reduced-motion | Sin librerías externas; accesibilidad |
| 2026-12-09 | Fase 2: el test recalcula el hash de la CSP cuando cambia formulas.js y falla si no coincide | Evita CSP rota en silencio |
| 2026-12-09 | Fase 2 no se abre hasta "aprobado Fase 1"; luego rama feat/phase-2-formulas desde main actualizado, sin encadenar PRs | Una fase a la vez |
| 2026-12-09 | .gitattributes en la raíz con `* text=auto eol=lf` | Con autocrlf en Windows, neuron.js quedaba en CRLF y el hash SHA-256 de la CSP/SRI (calculado sobre LF, como lo sirve GitHub Pages) no coincidía |
