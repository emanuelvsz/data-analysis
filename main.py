"""
Orquestrador principal do pipeline de estimativa de preços de automóveis usados.

Executa sequencialmente: ingestão → pré-processamento → treinamento → avaliação.
"""

from src.evaluation.evaluate import evaluate_predictions
from src.ingestion.load_data import load_raw_dataset
from src.models.train_model import train_and_save_regressor
from src.preprocessing.preprocess import clean_and_scale_data


def main():
    """Executa o pipeline completo de ponta a ponta."""
    print("=" * 50)
    print("  🚗 Pipeline: Estimativa de Preço de Automóveis")
    print("=" * 50)

    print("\n[1/4] Ingestão de dados...")
    raw_df = load_raw_dataset("data/raw/used_cars.csv")

    print("\n[2/4] Pré-processamento e engenharia de features...")
    X_train, X_test, y_train, y_test = clean_and_scale_data(raw_df)
    print(f"   Treino: {X_train.shape[0]} amostras | Teste: {X_test.shape[0]} amostras")

    print("\n[3/4] Treinamento do modelo...")
    model = train_and_save_regressor(X_train, y_train)

    print("\n[4/4] Avaliação do modelo...")
    predictions = model.predict(X_test)
    evaluate_predictions(y_test, predictions)

    print("✅ Pipeline executado com sucesso!")


if __name__ == "__main__":
    main()
