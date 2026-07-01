"""Módulo de treinamento e persistência do modelo de regressão."""

import joblib
from sklearn.base import RegressorMixin
from sklearn.ensemble import RandomForestRegressor

from src.utils.config import DEFAULT_MODEL_PATH, RANDOM_STATE, RF_N_ESTIMATORS
from src.utils.io import ensure_parent_dir


def _build_regressor() -> RandomForestRegressor:
    """
    Instancia o RandomForestRegressor com hiperparâmetros do projeto.

    :return: Modelo configurado e pronto para treino.
    """
    return RandomForestRegressor(
        n_estimators=RF_N_ESTIMATORS,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )


def train_and_save_regressor(
    X_train,
    y_train,
    save_path: str = DEFAULT_MODEL_PATH,
) -> RegressorMixin:
    """
    Treina um RandomForestRegressor e persiste o artefato em disco.

    :param X_train: Matriz de features de treino (já escalonada).
    :param y_train: Vetor alvo de treino.
    :param save_path: Caminho de destino para salvar o modelo (.pkl).
    :return: Objeto do modelo treinado.
    """
    print("🚀 Iniciando treinamento do RandomForestRegressor...")

    model = _build_regressor()
    model.fit(X_train, y_train)

    ensure_parent_dir(save_path)
    joblib.dump(model, save_path)
    print(f"✅ Modelo salvo com sucesso em: '{save_path}'")

    return model


if __name__ == "__main__":
    from src.ingestion.load_data import load_raw_dataset
    from src.preprocessing.preprocess import clean_and_scale_data
    from src.utils.config import DEFAULT_RAW_PATH

    raw_df = load_raw_dataset(DEFAULT_RAW_PATH)
    X_train, _, y_train, _, _ = clean_and_scale_data(raw_df)
    train_and_save_regressor(X_train, y_train)
