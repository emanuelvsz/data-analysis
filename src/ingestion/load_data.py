"""Módulo de ingestão de dados para o pipeline de estimativa de preços de automóveis."""

import argparse
import os

import numpy as np
import pandas as pd

from src.utils.config import (
    DEFAULT_RAW_PATH,
    KAGGLE_COLUMN_MAP,
    KAGGLE_DATASET,
    KAGGLE_SOURCE_FILE,
    PRICE_MAX,
    PRICE_MIN,
    USEFUL_COLUMNS,
    YEAR_MAX,
    YEAR_MIN,
)


def _normalize_kaggle_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Padroniza colunas do dataset Craigslist/Kaggle para o pipeline do projeto.

    :param df: DataFrame bruto baixado do Kaggle (vehicles.csv).
    :return: DataFrame com colunas normalizadas e registros inválidos removidos.
    """
    df = df.rename(columns=KAGGLE_COLUMN_MAP)
    available = [col for col in USEFUL_COLUMNS if col in df.columns]
    df = df[available].copy()
    df = df[df["price"].between(PRICE_MIN, PRICE_MAX)]
    df = df[df["year"].between(YEAR_MIN, YEAR_MAX)]
    return df


def _generate_mock_dataset(n_rows: int = 500) -> pd.DataFrame:
    """
    Gera um DataFrame simulado com dados realistas de carros usados.

    :param n_rows: Quantidade de registros a gerar.
    :return: DataFrame mockado com colunas brand, year, mileage e price.
    """
    rng = np.random.default_rng(42)
    brands = ["Toyota", "Ford", "Honda", "Chevrolet", "Volkswagen", "Hyundai", "Fiat"]
    brand_factors = {
        "Toyota": 1.1, "Honda": 1.08, "Ford": 0.95,
        "Chevrolet": 0.92, "Volkswagen": 1.0,
        "Hyundai": 0.97, "Fiat": 0.88,
    }

    years = rng.integers(2015, 2024, size=n_rows)
    mileage = rng.integers(5_000, 150_000, size=n_rows)
    brand = rng.choice(brands, size=n_rows)

    base_price = 80_000 - (2023 - years) * 4_500 - mileage * 0.15
    factors = np.array([brand_factors.get(b, 1.0) for b in brand])
    price = np.clip(
        base_price * factors + rng.normal(0, 3_000, n_rows),
        8_000, 120_000,
    ).astype(int)

    return pd.DataFrame({
        "brand": brand,
        "year": years,
        "mileage": mileage,
        "price": price,
    })


def _print_dataset_info(df: pd.DataFrame, message: str) -> None:
    """
    Exibe mensagem informativa com dimensões do DataFrame.

    :param df: DataFrame carregado ou gerado.
    :param message: Texto descritivo da operação realizada.
    """
    rows, cols = df.shape
    print(message)
    print(f"   Dimensões: {rows} linhas × {cols} colunas.")


def download_kaggle_dataset(dest_path: str = DEFAULT_RAW_PATH) -> str:
    """
    Baixa o dataset do Kaggle via kagglehub e salva em data/raw/used_cars.csv.

    :param dest_path: Caminho de destino do CSV normalizado.
    :return: Caminho absoluto do arquivo salvo.
    """
    import kagglehub

    from src.utils.io import ensure_parent_dir

    print(f"📥 Baixando dataset '{KAGGLE_DATASET}' do Kaggle...")
    cache_path = kagglehub.dataset_download(KAGGLE_DATASET)
    print(f"   Cache local: {cache_path}")

    source_csv = os.path.join(cache_path, KAGGLE_SOURCE_FILE)
    if not os.path.isfile(source_csv):
        raise FileNotFoundError(
            f"Arquivo '{KAGGLE_SOURCE_FILE}' não encontrado em '{cache_path}'."
        )

    df = _normalize_kaggle_columns(pd.read_csv(source_csv))
    ensure_parent_dir(dest_path)
    df.to_csv(dest_path, index=False)

    _print_dataset_info(df, f"✅ Dataset salvo em '{dest_path}'.")
    return os.path.abspath(dest_path)


def load_raw_dataset(file_path: str = DEFAULT_RAW_PATH) -> pd.DataFrame:
    """
    Carrega o dataset bruto de carros usados a partir de um arquivo CSV.

    Se o arquivo não existir, gera automaticamente um dataset simulado para
    permitir a execução do pipeline sem dependência do download do Kaggle.

    :param file_path: Caminho absoluto ou relativo para o arquivo CSV.
    :return: DataFrame contendo os dados brutos do dataset.
    """
    if os.path.isfile(file_path):
        df = pd.read_csv(file_path)
        _print_dataset_info(df, f"✅ Dataset carregado com sucesso de '{file_path}'.")
        return df

    print(f"\033[93m⚠️  Arquivo não encontrado: '{file_path}'.\033[0m")
    print("   Gerando dataset simulado para continuidade do pipeline...")
    df = _generate_mock_dataset()
    _print_dataset_info(df, "   Dataset simulado criado.")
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
