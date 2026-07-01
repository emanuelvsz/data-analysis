"""Engenharia de features para o pipeline de precificação de veículos."""

from typing import Dict, List

import pandas as pd

from src.utils.config import REFERENCE_YEAR

# Justificativa documentada das features utilizadas (critério §4.5 do projeto IFAL)
FEATURE_JUSTIFICATION: Dict[str, str] = {
    "brand": "Marca influencia valor de revenda e percepção de qualidade no mercado.",
    "year": "Ano de fabricação reflete geração do modelo e avanço tecnológico.",
    "mileage": "Quilometragem indica desgaste e uso acumulado do veículo.",
    "car_age": "Idade derivada (ano ref. − year); correlaciona depreciação temporal.",
    "fuel": "Tipo de combustível afeta custo de manutenção e demanda regional.",
    "transmission": "Transmissão (automática/manual) altera perfil de compradores.",
    "condition": "Estado declarado do veículo impacta diretamente o preço pedido.",
    "type": "Carroceria (sedan, pickup, SUV) define segmento e faixa de preço.",
}


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cria features derivadas a partir dos atributos brutos do veículo.

    Atualmente adiciona ``car_age`` (idade do carro em anos), que captura
    depreciação de forma complementar ao ano de fabricação.

    :param df: DataFrame limpo com colunas numéricas e categóricas.
    :return: DataFrame com features derivadas adicionadas.
    """
    df_features = df.copy()

    if "year" in df_features.columns:
        df_features["car_age"] = REFERENCE_YEAR - df_features["year"]

    return df_features


def get_feature_columns(target_column: str = "price") -> List[str]:
    """
    Retorna a lista de colunas de entrada selecionadas para o modelo.

    :param target_column: Nome da coluna alvo a excluir da lista.
    :return: Lista ordenada de nomes de features selecionadas.
    """
    return sorted(
        col for col in FEATURE_JUSTIFICATION if col != target_column
    )


def get_feature_justification() -> Dict[str, str]:
    """
    Retorna o dicionário de justificativas das features selecionadas.

    :return: Mapeamento feature → justificativa textual.
    """
    return FEATURE_JUSTIFICATION.copy()
