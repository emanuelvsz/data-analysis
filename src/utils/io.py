"""Utilitários de entrada/saída compartilhados pelo pipeline."""

import json
import os
from typing import Any


def ensure_parent_dir(file_path: str) -> None:
    """
    Garante que o diretório pai de um arquivo exista.

    :param file_path: Caminho do arquivo cujo diretório pai será criado.
    """
    parent_dir = os.path.dirname(file_path)
    if parent_dir:
        os.makedirs(parent_dir, exist_ok=True)


def save_json(data: dict[str, Any], file_path: str) -> None:
    """
    Persiste um dicionário em formato JSON.

    :param data: Conteúdo a serializar.
    :param file_path: Caminho de destino do arquivo.
    """
    ensure_parent_dir(file_path)
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
