"""Geração de gráficos de avaliação do modelo de regressão."""

from pathlib import Path
from typing import List, Optional

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from src.utils.config import FIGURES_DIR
from src.utils.io import ensure_parent_dir


def _figures_dir() -> Path:
    path = Path(FIGURES_DIR)
    path.mkdir(parents=True, exist_ok=True)
    return path


def save_feature_importance_plot(
    model,
    feature_names: List[str],
    save_path: Optional[str] = None,
    top_n: int = 15,
) -> str:
    """
    Gera gráfico de barras com as features mais importantes do modelo.

    :param model: Modelo treinado com atributo ``feature_importances_``.
    :param feature_names: Nomes das colunas na ordem do treino.
    :param save_path: Caminho de destino (padrão: metrics/figures/feature_importance.png).
    :param top_n: Quantidade de features a exibir.
    :return: Caminho absoluto do arquivo salvo.
    """
    if save_path is None:
        save_path = str(_figures_dir() / "feature_importance.png")

    ensure_parent_dir(save_path)

    importances = model.feature_importances_
    indices = np.argsort(importances)[::-1][:top_n]
    labels = [feature_names[i] for i in indices]
    values = importances[indices]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.barh(range(len(labels)), values[::-1], color="#00B4D8")
    ax.set_yticks(range(len(labels)))
    ax.set_yticklabels(labels[::-1])
    ax.set_xlabel("Importância")
    ax.set_title(f"Top {top_n} Features — Random Forest")
    ax.invert_yaxis()
    plt.tight_layout()
    plt.savefig(save_path, dpi=120, bbox_inches="tight")
    plt.close()

    return save_path


def save_prediction_scatter_plot(
    y_true,
    y_pred,
    save_path: Optional[str] = None,
    sample_size: int = 5000,
) -> str:
    """
    Gera scatter plot de preços reais vs. preditos.

    :param y_true: Valores reais da variável alvo.
    :param y_pred: Valores preditos pelo modelo.
    :param save_path: Caminho de destino (padrão: metrics/figures/predicted_vs_actual.png).
    :param sample_size: Máximo de pontos plotados (amostragem aleatória).
    :return: Caminho absoluto do arquivo salvo.
    """
    if save_path is None:
        save_path = str(_figures_dir() / "predicted_vs_actual.png")

    ensure_parent_dir(save_path)

    y_true = np.asarray(y_true)
    y_pred = np.asarray(y_pred)

    if len(y_true) > sample_size:
        rng = np.random.default_rng(42)
        idx = rng.choice(len(y_true), sample_size, replace=False)
        y_true = y_true[idx]
        y_pred = y_pred[idx]

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.scatter(y_true, y_pred, alpha=0.25, s=12, color="#0F2041")
    lim_min = min(y_true.min(), y_pred.min())
    lim_max = max(y_true.max(), y_pred.max())
    ax.plot([lim_min, lim_max], [lim_min, lim_max], "--", color="#FF6B35", linewidth=2, label="Predição perfeita")
    ax.set_xlabel("Preço Real (USD)")
    ax.set_ylabel("Preço Predito (USD)")
    ax.set_title("Predito vs. Real")
    ax.legend()
    plt.tight_layout()
    plt.savefig(save_path, dpi=120, bbox_inches="tight")
    plt.close()

    return save_path
