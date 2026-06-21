"""Testes unitários do pipeline de estimativa de preços de automóveis."""

import numpy as np
import pandas as pd
import pytest
from sklearn.metrics import mean_absolute_error, r2_score

from src.preprocessing.preprocess import clean_and_scale_data


def test_evaluation_metrics_logic():
    """
    Verifica que predições perfeitas resultam em MAE = 0.0 e R² = 1.0.
    """
    y_true = np.array([20000, 30000])
    y_pred = np.array([20000, 30000])

    mae = mean_absolute_error(y_true, y_pred)
    r2 = r2_score(y_true, y_pred)

    assert mae == 0.0
    assert r2 == 1.0


def test_data_split_dimensions():
    """
    Verifica que a divisão treino/teste preserva todas as linhas e features.
    """
    df = pd.DataFrame({
        "brand": ["Toyota", "Ford", "Honda", "Chevrolet", "Volkswagen"] * 20,
        "year": [2018, 2019, 2020, 2021, 2022] * 20,
        "mileage": [50000, 60000, 70000, 80000, 90000] * 20,
        "price": [35000, 40000, 45000, 50000, 55000] * 20,
    })

    X_train, X_test, y_train, y_test = clean_and_scale_data(df)

    total_samples = len(y_train) + len(y_test)
    assert total_samples == len(df)

    assert X_train.shape[0] == len(y_train)
    assert X_test.shape[0] == len(y_test)
    assert X_train.shape[1] == X_test.shape[1]
    assert X_train.shape[1] > 0

    assert len(y_train) == pytest.approx(len(df) * 0.8, abs=1)
    assert len(y_test) == pytest.approx(len(df) * 0.2, abs=1)
