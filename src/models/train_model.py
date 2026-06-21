"""Módulo de treinamento e persistência do modelo de regressão."""

import os

import joblib
from sklearn.ensemble import RandomForestRegressor


def train_and_save_regressor(X_train, y_train,
                             save_path: str = "models_saved/random_forest_car_model.pkl"):
    """
    Treina um RandomForestRegressor e persiste o artefato em disco.

    :param X_train: Matriz de features de treino (já escalonada).
    :param y_train: Vetor alvo de treino.
    :param save_path: Caminho de destino para salvar o modelo (.pkl).
    :return: Objeto do modelo treinado.
    """
    print("🚀 Iniciando treinamento do RandomForestRegressor...")

    model = RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1,
    )
    model.fit(X_train, y_train)

    parent_dir = os.path.dirname(save_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)

    joblib.dump(model, save_path)
    print(f"✅ Modelo salvo com sucesso em: '{save_path}'")

    return model


if __name__ == "__main__":
    from src.ingestion.load_data import load_raw_dataset
    from src.preprocessing.preprocess import clean_and_scale_data

    raw_df = load_raw_dataset("data/raw/used_cars.csv")
    X_train, X_test, y_train, y_test = clean_and_scale_data(raw_df)
    trained_model = train_and_save_regressor(X_train, y_train)
