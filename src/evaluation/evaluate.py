"""Módulo de avaliação de desempenho do modelo de regressão."""

import json
import os

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def evaluate_predictions(y_true, y_pred, save_metrics_path: str = "metrics/results.json"):
    """
    Calcula métricas de regressão, persiste em JSON e exibe sumário no terminal.

    :param y_true: Valores reais da variável alvo.
    :param y_pred: Valores preditos pelo modelo.
    :param save_metrics_path: Caminho para salvar o dicionário de métricas.
    :return: Dicionário com MAE, MSE, RMSE e R².
    """
    mae = mean_absolute_error(y_true, y_pred)
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_true, y_pred)

    metrics = {
        "MAE": round(float(mae), 2),
        "MSE": round(float(mse), 2),
        "RMSE": round(float(rmse), 2),
        "R2": round(float(r2), 4),
    }

    parent_dir = os.path.dirname(save_metrics_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    with open(save_metrics_path, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=4, ensure_ascii=False)

    print("\n" + "=" * 40)
    print("       📊 MÉTRICAS DE DESEMPENHO")
    print("=" * 40)
    print(f"  MAE  (Erro Absoluto Médio):  {metrics['MAE']:>10.2f}")
    print(f"  MSE  (Erro Quadrático Médio): {metrics['MSE']:>10.2f}")
    print(f"  RMSE (Raiz do MSE):           {metrics['RMSE']:>10.2f}")
    print(f"  R²   (Coef. Determinação):    {metrics['R2']:>10.4f}")
    print("=" * 40)
    print(f"  Métricas salvas em: '{save_metrics_path}'\n")

    return metrics


if __name__ == "__main__":
    import joblib

    from src.ingestion.load_data import load_raw_dataset
    from src.preprocessing.preprocess import clean_and_scale_data

    raw_df = load_raw_dataset("data/raw/used_cars.csv")
    X_train, X_test, y_train, y_test = clean_and_scale_data(raw_df)

    model = joblib.load("models_saved/random_forest_car_model.pkl")
    predictions = model.predict(X_test)
    evaluate_predictions(y_test, predictions)
