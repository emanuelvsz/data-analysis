"""Testes unitários do pipeline de estimativa de preços de automóveis."""

import os

import numpy as np
import pandas as pd
import pytest

from src.evaluation.evaluate import compute_regression_metrics
from src.features.engineering import engineer_features, get_feature_columns
from src.ingestion.load_data import load_raw_dataset
from src.preprocessing.preprocess import clean_and_scale_data


def test_evaluation_metrics_logic():
    """
    Verifica que predições perfeitas resultam em MAE = 0.0 e R² = 1.0.
    """
    y_true = np.array([20000, 30000])
    y_pred = np.array([20000, 30000])

    metrics = compute_regression_metrics(y_true, y_pred)

    assert metrics["MAE"] == 0.0
    assert metrics["R2"] == 1.0


def test_data_split_dimensions():
    """
    Verifica que a divisão treino/teste preserva todas as linhas e features.
    """
    df = pd.DataFrame({
        "brand": ["Toyota", "Ford", "Honda", "Chevrolet", "Volkswagen"] * 20,
        "year": [2018, 2019, 2020, 2021, 2022] * 20,
        "mileage": [50000, 60000, 70000, 80000, 90000] * 20,
        "price": [35000, 40000, 45000, 50000, 55000] * 20,
        "fuel": ["gas"] * 100,
        "transmission": ["automatic"] * 100,
        "condition": ["good"] * 100,
        "type": ["sedan"] * 100,
    })

    X_train, X_test, y_train, y_test, feature_names = clean_and_scale_data(
        df, save_processed_path="data/processed/test_processed.csv",
    )

    assert len(y_train) + len(y_test) == len(df)
    assert X_train.shape[0] == len(y_train)
    assert X_test.shape[0] == len(y_test)
    assert X_train.shape[1] == X_test.shape[1]
    assert len(feature_names) > 0
    assert len(y_train) == pytest.approx(len(df) * 0.8, abs=1)
    assert len(y_test) == pytest.approx(len(df) * 0.2, abs=1)

    os.remove("data/processed/test_processed.csv")


def test_engineer_features_adds_car_age():
    """
    Verifica que a feature derivada car_age é criada corretamente.
    """
    df = pd.DataFrame({"year": [2020, 2015, 2010], "price": [30000, 25000, 20000]})
    result = engineer_features(df)

    assert "car_age" in result.columns
    assert list(result["car_age"]) == [4, 9, 14]


def test_get_feature_columns_includes_car_age():
    """
    Verifica que car_age está na lista de features selecionadas.
    """
    columns = get_feature_columns()
    assert "car_age" in columns
    assert "price" not in columns


def test_load_raw_dataset_fallback_mock():
    """
    Verifica que arquivo inexistente gera dataset simulado sem erro.
    """
    df = load_raw_dataset("data/raw/__arquivo_inexistente__.csv")
    assert len(df) > 0
    assert "price" in df.columns
    assert "brand" in df.columns
