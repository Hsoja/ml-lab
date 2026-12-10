"""Ejemplos numéricos de las 5 tarjetas estáticas (🧪 valores simulados, replicables a mano).

Las funciones mínimas viven aquí para fijar el número esperado; PCA está en models/pca.py.
Convención: sign(0) = +1.
"""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from models.neuron import sigmoid  # noqa: E402
from models.pca import project, top_component  # noqa: E402


def sign(value):
    """sign(0) = +1 (convención documentada)."""
    return 1 if value >= 0 else -1


def _finite(*arrays):
    for a in arrays:
        if not np.all(np.isfinite(np.asarray(a, dtype=float))):
            raise ValueError("NaN or inf is not allowed")


# --- Naive Bayes: P(C|x) ∝ P(C) ∏ P(xi|C) ---
def naive_bayes(priors, likelihoods):
    """priors: {clase: P(C)}; likelihoods: {clase: [P(xi|C), ...]}. Devuelve P(C|x) normalizada."""
    for c, p in priors.items():
        probs = [p, *likelihoods[c]]
        _finite(probs)
        if any(not 0 <= q <= 1 for q in probs):
            raise ValueError("probabilities must be between 0 and 1")
    raw = {c: priors[c] * math.prod(likelihoods[c]) for c in priors}
    total = sum(raw.values())
    if total == 0:
        raise ValueError("all classes have probability 0")
    return {c: v / total for c, v in raw.items()}


def test_naive_bayes_spam_example():
    post = naive_bayes({"spam": 0.4, "ham": 0.6},
                       {"spam": [0.5, 0.1], "ham": [0.05, 0.4]})  # gratis, reunión
    assert 0.4 * 0.5 * 0.1 == pytest.approx(0.02)   # a mano: spam sin normalizar
    assert 0.6 * 0.05 * 0.4 == pytest.approx(0.012)  # a mano: ham sin normalizar
    assert post["spam"] == pytest.approx(0.625)
    assert post["ham"] == pytest.approx(0.375)
    assert sum(post.values()) == pytest.approx(1.0)


def test_naive_bayes_invalid():
    with pytest.raises(ValueError):
        naive_bayes({"a": 1.2}, {"a": [0.5]})
    with pytest.raises(ValueError):
        naive_bayes({"a": 0.0}, {"a": [0.5]})
    with pytest.raises(ValueError):
        naive_bayes({"a": math.nan}, {"a": [0.5]})


# --- Perceptron: f(x) = sign(sum wi xi + w0) ---
def perceptron(x, w, w0):
    _finite(x, w, [w0])
    if len(x) != len(w) or len(x) == 0:
        raise ValueError("x and w must be non-empty and have the same length")
    return sign(float(np.dot(w, x) + w0))


def test_perceptron_and_gate():
    assert perceptron([1, 1], [1, 1], -1.5) == 1    # 1 + 1 - 1.5 = 0.5
    assert perceptron([1, 0], [1, 1], -1.5) == -1   # 1 + 0 - 1.5 = -0.5


def test_perceptron_sign_zero_is_plus_one():
    assert perceptron([1, 1], [1, 1], -2.0) == 1    # suma exacta 0 → +1


def test_perceptron_invalid():
    with pytest.raises(ValueError):
        perceptron([1], [1, 1], 0)
    with pytest.raises(ValueError):
        perceptron([math.nan, 1], [1, 1], 0)


# --- Neural Network: f(x) = σ(sum wi xi + b) por capa ---
def layer(x, weights, biases):
    _finite(x, weights, biases)
    return sigmoid(np.asarray(weights, dtype=float) @ np.asarray(x, dtype=float) + np.asarray(biases, dtype=float))


def test_neural_network_two_layers():
    hidden = layer([1, 1], [[1, 1], [1, -2]], [-1, 0])
    assert hidden == pytest.approx([0.7311, 0.2689], abs=0.0001)   # σ(1) y σ(-1)
    z = 3 * hidden[0] + 1 * hidden[1] - 1
    assert z == pytest.approx(1.4621, abs=0.0001)
    out = layer(hidden, [[3, 1]], [-1])
    assert out[0] == pytest.approx(0.8119, abs=0.0001)


def test_neural_network_invalid():
    with pytest.raises(ValueError):
        layer([math.inf, 1], [[1, 1]], [0])


# --- PCA: A v = λ v, f(x) = v^T (x - x̄) ---
def test_pca_example():
    cov = [[2, 1], [1, 2]]
    lam, v = top_component(cov)
    assert lam == pytest.approx(3.0)
    assert v == pytest.approx([1 / math.sqrt(2), 1 / math.sqrt(2)])
    assert np.asarray(cov) @ v == pytest.approx(lam * v)          # A v = λ v
    assert project([3, 2], [1, 1], v) == pytest.approx(2.1213, abs=0.0001)  # 3/√2


def test_pca_invalid():
    with pytest.raises(ValueError):
        top_component([[1, 2], [3, 4]])      # no simétrica
    with pytest.raises(ValueError):
        top_component([[1, 2, 3]])           # no cuadrada
    with pytest.raises(ValueError):
        project([1, 2], [1], [1, 0])


# --- SVM: f(x) = sign(sum αi yi K(xi,x) + b), kernel RBF ---
def rbf(a, b, sigma):
    return math.exp(-float(np.sum((np.asarray(a, float) - np.asarray(b, float)) ** 2)) / (2 * sigma ** 2))


def svm_score(vectors, alphas, ys, x, sigma, b=0.0):
    """Ilustrativo: los α vienen dados, no se entrenó ningún SVM."""
    _finite(vectors, alphas, ys, x, [sigma, b])
    if sigma <= 0:
        raise ValueError("sigma must be > 0")
    return sum(a * y * rbf(v, x, sigma) for v, a, y in zip(vectors, alphas, ys)) + b


VECTORS, ALPHAS, YS = [[0, 0], [2, 0]], [1, 1], [1, -1]


def test_svm_rbf_example():
    assert rbf([0, 0], [0.5, 0], 1) == pytest.approx(0.8825, abs=0.0001)
    assert rbf([2, 0], [0.5, 0], 1) == pytest.approx(0.3247, abs=0.0001)
    f = svm_score(VECTORS, ALPHAS, YS, [0.5, 0], 1)
    assert f == pytest.approx(0.5578, abs=0.0001)
    assert sign(f) == 1


def test_svm_sign_zero_is_plus_one():
    f = svm_score(VECTORS, ALPHAS, YS, [1, 0], 1)   # punto medio: K1 = K2
    assert f == pytest.approx(0.0)
    assert sign(f) == 1


def test_svm_invalid():
    with pytest.raises(ValueError):
        svm_score(VECTORS, ALPHAS, YS, [0.5, 0], 0)
