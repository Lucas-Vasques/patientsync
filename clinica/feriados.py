import logging
from datetime import date
from functools import lru_cache

import requests

logger = logging.getLogger(__name__)
URL = "https://brasilapi.com.br/api/feriados/v1/{ano}"


class ConsultaFeriadosIndisponivel(Exception):
    pass


@lru_cache(maxsize=8)
def _buscar_feriados(ano):
    resposta = requests.get(URL.format(ano=ano), timeout=5)
    resposta.raise_for_status()
    dados = resposta.json()
    if not isinstance(dados, list):
        raise ValueError("Resposta de feriados inválida.")
    feriados = {}
    for item in dados:
        if not isinstance(item, dict):
            raise ValueError("Registro de feriado inválido.")
        dia, nome = item.get("date"), item.get("name")
        if not isinstance(dia, str) or not isinstance(nome, str) or not nome.strip():
            raise ValueError("Campos de feriado inválidos.")
        data = date.fromisoformat(dia)
        if data.year != ano:
            raise ValueError("Ano do feriado inválido.")
        feriados[data.isoformat()] = nome
    return feriados


def nome_do_feriado(data):
    try:
        return _buscar_feriados(data.year).get(data.isoformat())
    except (requests.RequestException, ValueError) as erro:
        logger.warning("Não foi possível consultar feriados da BrasilAPI.")
        raise ConsultaFeriadosIndisponivel from erro
