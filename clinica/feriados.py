import logging
import requests
from functools import lru_cache

logger = logging.getLogger(__name__)

URL = "https://brasilapi.com.br/api/feriados/v1/{ano}"


@lru_cache(maxsize=8)
def _buscar_feriados(ano):
    """Pergunta à BrasilAPI os feriados do ano e guarda a resposta na memória."""
    resposta = requests.get(URL.format(ano=ano), timeout=5)
    resposta.raise_for_status()
    return {item["date"]: item["name"] for item in resposta.json()}


def nome_do_feriado(data):
    """Recebe uma data (date). Devolve o nome do feriado, ou None se não for feriado."""
    try:
        return _buscar_feriados(data.year).get(data.isoformat())
    except (requests.RequestException, ValueError):
        # Se a API estiver fora do ar, o sistema continua funcionando, só sem o alerta.
        logger.warning("Não foi possível consultar feriados da BrasilAPI.")
        return None