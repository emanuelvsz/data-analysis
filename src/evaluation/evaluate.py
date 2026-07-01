"""Módulo de avaliação de desempenho do modelo de regressão."""

from typing import Any, List, Optional

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

from src.evaluation.plots import save_feature_importance_plot, save_prediction_scatter_plot
from src.utils.config import DEFAULT_METRICS_PATH
from src.utils.io import save_json


def compute_regression_metrics(y_true, y_pred) -> dict[str, float]:
    """
    Calcula as métricas obrigatórias de regressão.

    :param y_true: Valores reais da variável alvo.
    :param y_pred: Valores preditos pelo modelo.
    :return: Dicionário com MAE, MSE, RMSE e R² arredondados.
    """
    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_true, y_pred)

    return {
        "MAE": round(float(mae), 2),
        "MSE": round(float(mse), 2),
        "RMSE": round(float(rmse), 2),
        "R2": round(float(r2), 4),
    }


def _print_metrics_summary(metrics: dict[str, float], save_path: str) -> None:
    """
    Exibe sumário formatado das métricas no terminal.

    :param metrics: Dicionário de métricas calculadas.
    :param save_path: Caminho onde as métricas foram persistidas.
    """
    print("\n" + "=" * 40)
    print("       📊 MÉTRICAS DE DESEMPENHO")
    print("=" * 40)
    print(f"  MAE  (Erro Absoluto Médio):  {metrics['MAE']:>10.2f}")
    print(f"  MSE  (Erro Quadrático Médio): {metrics['MSE']:>10.2f}")
    print(f"  RMSE (Raiz do MSE):           {metrics['RMSE']:>10.2f}")
    print(f"  R²   (Coef. Determinação):    {metrics['R2']:>10.4f}")
    print("=" * 40)
    print(f"  Métricas salvas em: '{save_path}'\n")


def evaluate_predictions(
    y_true,
    y_pred,
    save_metrics_path: str = DEFAULT_METRICS_PATH,
    model=None,
    feature_names: Optional[List[str]] = None,
) -> dict[str, Any]:
    """
    Calcula métricas, gera gráficos de avaliação e persiste resultados.

    :param y_true: Valores reais da variável alvo.
    :param y_pred: Valores preditos pelo modelo.
    :param save_metrics_path: Caminho para salvar o dicionário de métricas.
    :param model: Modelo treinado (opcional, para gráfico de importância).
    :param feature_names: Nomes das features (opcional, para gráfico de importância).
    :return: Dicionário com MAE, MSE, RMSE e R².
    """
    metrics = compute_regression_metrics(y_true, y_pred)
    save_json(metrics, save_metrics_path)
    _print_metrics_summary(metrics, save_metrics_path)

    scatter_path = save_prediction_scatter_plot(y_true, y_pred)
    print(f"   Gráfico predito vs. real: '{scatter_path}'")

    if model is not None and feature_names is not None:
        importance_path = save_feature_importance_plot(model, feature_names)
        print(f"   Gráfico importância features: '{importance_path}'")

    return metrics


if __name__ == "__main__":
    import joblib

    from src.ingestion.load_data import load_raw_dataset
    from src.preprocessing.preprocess import clean_and_scale_data
    from src.utils.config import DEFAULT_MODEL_PATH, DEFAULT_RAW_PATH

    raw_df = load_raw_dataset(DEFAULT_RAW_PATH)
    _, X_test, _, y_test, feature_names = clean_and_scale_data(raw_df)

    trained_model = joblib.load(DEFAULT_MODEL_PATH)
    predictions = trained_model.predict(X_test)
    evaluate_predictions(y_test, predictions, model=trained_model, feature_names=feature_names)
