"""Módulo de pré-processamento e engenharia de features para o pipeline ML."""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def clean_and_scale_data(df: pd.DataFrame, target_column: str = "price"):
    """
    Limpa, codifica e normaliza os dados para modelagem de regressão.

    Remove linhas com target nulo, imputa valores ausentes (mediana para
    numéricas, moda para categóricas), aplica One-Hot Encoding e divide
    os dados em conjuntos de treino e teste escalonados.

    :param df: DataFrame bruto ou parcialmente processado.
    :param target_column: Nome da coluna alvo contínua (padrão: 'price').
    :return: Tupla (X_train_scaled, X_test_scaled, y_train, y_test).
    """
    df_clean = df.copy()

    df_clean = df_clean.dropna(subset=[target_column])

    for column in df_clean.columns:
        if column == target_column:
            continue

        if df_clean[column].isnull().any():
            if pd.api.types.is_numeric_dtype(df_clean[column]):
                df_clean[column] = df_clean[column].fillna(df_clean[column].median())
            else:
                mode_value = df_clean[column].mode()
                fill_value = mode_value.iloc[0] if not mode_value.empty else "Unknown"
                df_clean[column] = df_clean[column].fillna(fill_value)

    y = df_clean[target_column]
    X = df_clean.drop(columns=[target_column])

    categorical_cols = X.select_dtypes(include=["object", "category"]).columns
    if len(categorical_cols) > 0:
        X = pd.get_dummies(X, columns=categorical_cols, drop_first=True)
        X = X.astype(float)

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    return X_train_scaled, X_test_scaled, y_train, y_test


if __name__ == "__main__":
    from src.ingestion.load_data import load_raw_dataset

    raw_df = load_raw_dataset("data/raw/used_cars.csv")
    X_train, X_test, y_train, y_test = clean_and_scale_data(raw_df)

    print(f"\n✅ Pré-processamento concluído.")
    print(f"   Treino: {X_train.shape[0]} amostras × {X_train.shape[1]} features")
    print(f"   Teste:  {X_test.shape[0]} amostras × {X_test.shape[1]} features")
