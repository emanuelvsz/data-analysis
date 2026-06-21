"""Módulo de ingestão de dados para o pipeline de estimativa de preços de automóveis."""

import argparse
import os

import numpy as np
import pandas as pd

KAGGLE_DATASET = "austinreese/craigslist-carstrucks-data"
DEFAULT_RAW_PATH = "data/raw/used_cars.csv"


def _normalize_kaggle_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Padroniza colunas do dataset Craigslist/Kaggle para o pipeline do projeto.

    :param df: DataFrame bruto baixado do Kaggle (vehicles.csv).
    :return: DataFrame com colunas normalizadas e registros inválidos removidos.
    """
    df = df.rename(columns={"manufacturer": "brand", "odometer": "mileage"})

    useful_columns = [
        "brand", "year", "mileage", "price",
        "fuel", "transmission", "condition", "type",
    ]
    available = [col for col in useful_columns if col in df.columns]
    df = df[available].copy()

    df = df[df["price"].between(500, 200_000)]
    df = df[df["year"].between(1990, 2024)]

    return df


def download_kaggle_dataset(dest_path: str = DEFAULT_RAW_PATH) -> str:
    """
    Baixa o dataset do Kaggle via kagglehub e salva em data/raw/used_cars.csv.

    :param dest_path: Caminho de destino do CSV normalizado.
    :return: Caminho absoluto do arquivo salvo.
    """
    import kagglehub

    print(f"📥 Baixando dataset '{KAGGLE_DATASET}' do Kaggle...")
    cache_path = kagglehub.dataset_download(KAGGLE_DATASET)
    print(f"   Cache local: {cache_path}")

    source_csv = os.path.join(cache_path, "vehicles.csv")
    if not os.path.isfile(source_csv):
        raise FileNotFoundError(
            f"Arquivo 'vehicles.csv' não encontrado em '{cache_path}'."
        )

    df = pd.read_csv(source_csv)
    df = _normalize_kaggle_columns(df)

    os.makedirs(os.path.dirname(dest_path) or ".", exist_ok=True)
    df.to_csv(dest_path, index=False)

    rows, cols = df.shape
    print(f"✅ Dataset salvo em '{dest_path}'.")
    print(f"   Dimensões: {rows} linhas × {cols} colunas.")
    return os.path.abspath(dest_path)


def _generate_mock_dataset(n_rows: int = 500) -> pd.DataFrame:
    """
    Gera um DataFrame simulado com dados realistas de carros usados.

    :param n_rows: Quantidade de registros a gerar.
    :return: DataFrame mockado com colunas brand, year, mileage e price.
    """
    rng = np.random.default_rng(42)
    brands = ["Toyota", "Ford", "Honda", "Chevrolet", "Volkswagen", "Hyundai", "Fiat"]

    years = rng.integers(2015, 2024, size=n_rows)
    mileage = rng.integers(5_000, 150_000, size=n_rows)
    brand = rng.choice(brands, size=n_rows)

    base_price = 80_000 - (2023 - years) * 4_500 - mileage * 0.15
    brand_factor = np.array([{"Toyota": 1.1, "Honda": 1.08, "Ford": 0.95,
                              "Chevrolet": 0.92, "Volkswagen": 1.0,
                              "Hyundai": 0.97, "Fiat": 0.88}.get(b, 1.0)
                             for b in brand])
    price = np.clip(base_price * brand_factor + rng.normal(0, 3_000, n_rows),
                    8_000, 120_000).astype(int)

    return pd.DataFrame({
        "brand": brand,
        "year": years,
        "mileage": mileage,
        "price": price,
    })


def load_raw_dataset(file_path: str) -> pd.DataFrame:
    """
    Carrega o dataset bruto de carros usados a partir de um arquivo CSV.

    Se o arquivo não existir, gera automaticamente um dataset simulado para
    permitir a execução do pipeline sem dependência do download do Kaggle.

    :param file_path: Caminho absoluto ou relativo para o arquivo CSV.
    :return: DataFrame contendo os dados brutos do dataset.
    """
    if os.path.isfile(file_path):
        df = pd.read_csv(file_path)
        rows, cols = df.shape
        print(f"✅ Dataset carregado com sucesso de '{file_path}'.")
        print(f"   Dimensões: {rows} linhas × {cols} colunas.")
        return df

    print(f"\033[93m⚠️  Arquivo não encontrado: '{file_path}'.\033[0m")
    print("   Gerando dataset simulado para continuidade do pipeline...")
    df = _generate_mock_dataset()
    rows, cols = df.shape
    print(f"   Dataset simulado criado: {rows} linhas × {cols} colunas.")
    return df


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ingestão de dados de carros usados")
    parser.add_argument(
        "--download",
        action="store_true",
        help="Baixa o dataset do Kaggle antes de carregar",
    )
    args = parser.parse_args()

    if args.download:
        download_kaggle_dataset(DEFAULT_RAW_PATH)

    dataset = load_raw_dataset(DEFAULT_RAW_PATH)
    print("\nPrévia dos dados:")
    print(dataset.head())
