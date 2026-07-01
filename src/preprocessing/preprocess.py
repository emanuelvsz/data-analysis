"""Módulo de pré-processamento para o pipeline ML."""

from typing import List, Tuple

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from src.features.engineering import engineer_features, get_feature_columns
from src.utils.config import (
    DEFAULT_PROCESSED_PATH,
    RANDOM_STATE,
    TARGET_COLUMN,
    TEST_SIZE,
)
from src.utils.io import ensure_parent_dir


def _drop_rows_with_null_target(df: pd.DataFrame, target_column: str) -> pd.DataFrame:
    """
    Remove linhas com valor nulo na variável alvo.

    :param df: DataFrame de entrada.
    :param target_column: Nome da coluna alvo.
    :return: DataFrame sem linhas com target nulo.
    """
    return df.dropna(subset=[target_column])


def _impute_missing_values(df: pd.DataFrame, target_column: str) -> pd.DataFrame:
    """
    Preenche valores ausentes com mediana (numéricas) ou moda (categóricas).

    :param df: DataFrame de entrada.
    :param target_column: Coluna alvo a ser ignorada na imputação.
    :return: DataFrame com valores ausentes tratados.
    """
    df_imputed = df.copy()

    for column in df_imputed.columns:
        if column == target_column or not df_imputed[column].isnull().any():
            continue

        if pd.api.types.is_numeric_dtype(df_imputed[column]):
            df_imputed[column] = df_imputed[column].fillna(df_imputed[column].median())
            continue

        mode_value = df_imputed[column].mode()
        fill_value = mode_value.iloc[0] if not mode_value.empty else "Unknown"
        df_imputed[column] = df_imputed[column].fillna(fill_value)

    return df_imputed


def _select_features(df: pd.DataFrame, target_column: str) -> pd.DataFrame:
    """
    Seleciona apenas as colunas relevantes para modelagem.

    :param df: DataFrame com features derivadas.
    :param target_column: Nome da coluna alvo.
    :return: DataFrame com colunas selecionadas + target.
    """
    selected = get_feature_columns(target_column) + [target_column]
    available = [col for col in selected if col in df.columns]
    return df[available].copy()


def _save_processed_dataset(df: pd.DataFrame, save_path: str) -> None:
    """
    Persiste o dataset processado (pré-encoding) em CSV.

    :param df: DataFrame processado.
    :param save_path: Caminho de destino.
    """
    ensure_parent_dir(save_path)
    df.to_csv(save_path, index=False)
    print(f"   Dataset processado salvo em: '{save_path}'")


def _encode_categorical_features(X: pd.DataFrame) -> pd.DataFrame:
    """
    Aplica One-Hot Encoding nas variáveis categóricas remanescentes.

    :param X: Matriz de features sem a coluna alvo.
    :return: DataFrame numérico com dummies (drop_first=True).
    """
    categorical_cols = X.select_dtypes(include=["object", "category"]).columns
    if len(categorical_cols) == 0:
        return X.astype(float)

    return pd.get_dummies(X, columns=categorical_cols, drop_first=True).astype(float)


def _split_and_scale(
    X: pd.DataFrame, y: pd.Series,
) -> Tuple[np.ndarray, np.ndarray, pd.Series, pd.Series, List[str]]:
    """
    Divide os dados em treino/teste e aplica StandardScaler sem data leakage.

    :param X: Matriz de features.
    :param y: Vetor alvo.
    :return: Tupla (X_train_scaled, X_test_scaled, y_train, y_test, feature_names).
    """
    feature_names = list(X.columns)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=TEST_SIZE, random_state=RANDOM_STATE,
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train_scaled, X_test_scaled, y_train, y_test, feature_names


def clean_and_scale_data(
    df: pd.DataFrame,
    target_column: str = TARGET_COLUMN,
    save_processed_path: str = DEFAULT_PROCESSED_PATH,
) -> Tuple[np.ndarray, np.ndarray, pd.Series, pd.Series, List[str]]:
    """
    Limpa, engenharia features, codifica e normaliza os dados para regressão.

    :param df: DataFrame bruto ou parcialmente processado.
    :param target_column: Nome da coluna alvo contínua (padrão: 'price').
    :param save_processed_path: Caminho para salvar CSV processado.
    :return: Tupla (X_train_scaled, X_test_scaled, y_train, y_test, feature_names).
    """
    df_clean = _drop_rows_with_null_target(df, target_column)
    df_clean = _impute_missing_values(df_clean, target_column)
    df_clean = engineer_features(df_clean)
    df_clean = _select_features(df_clean, target_column)

    _save_processed_dataset(df_clean, save_processed_path)

    y = df_clean[target_column]
    X = _encode_categorical_features(df_clean.drop(columns=[target_column]))

    return _split_and_scale(X, y)


if __name__ == "__main__":
    from src.ingestion.load_data import load_raw_dataset
    from src.utils.config import DEFAULT_RAW_PATH

    raw_df = load_raw_dataset(DEFAULT_RAW_PATH)
    X_train, X_test, y_train, y_test, feature_names = clean_and_scale_data(raw_df)

    print("\n✅ Pré-processamento concluído.")
    print(f"   Treino: {X_train.shape[0]} amostras × {X_train.shape[1]} features")
    print(f"   Teste:  {X_test.shape[0]} amostras × {X_test.shape[1]} features")
    print(f"   Features codificadas: {len(feature_names)}")
