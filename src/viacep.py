# IA: viacep.py - Consulta ViaCEP + tratamento de erros
import json  # IA:
from typing import Any, Dict, Tuple  # IA:
from urllib.request import Request, urlopen  # IA:
from urllib.error import HTTPError, URLError  # IA:

VIA_CEP_URL = "https://viacep.com.br/ws/{cep}/json/"  # IA:


def buscar_endereco_por_cep(cep_digits: str, timeout_sec: int = 6) -> Tuple[bool, Dict[str, Any], str]:  # IA:
    """
    Retorna: (ok, payload, mensagem_erro)
    ok=True: payload com chaves do ViaCEP (logradouro, bairro, localidade, uf, etc)
    ok=False: payload vazio e mensagem_erro preenchida
    """  # IA:
    if not cep_digits or len(cep_digits) != 8:  # IA:
        return False, {}, "CEP deve conter 8 dígitos."  # IA:

    url = VIA_CEP_URL.format(cep=cep_digits)  # IA:
    try:  # IA:
        req = Request(url, headers={"User-Agent": "Mozilla/5.0"})  # IA:
        with urlopen(req, timeout=timeout_sec) as resp:  # IA:
            raw = resp.read().decode("utf-8", errors="ignore")  # IA:
            if not raw:  # IA:
                return False, {}, "Resposta nula do ViaCEP."  # IA:
            data = json.loads(raw)  # IA:
    except (HTTPError, URLError):  # IA:
        return False, {}, "Sem internet, timeout ou ViaCEP indisponível."  # IA:
    except json.JSONDecodeError:  # IA:
        return False, {}, "Resposta inválida do ViaCEP (JSON inválido)."  # IA:
    except Exception:  # IA:
        return False, {}, "Erro inesperado ao consultar ViaCEP."  # IA:

    if isinstance(data, dict) and data.get("erro") is True:  # IA:
        return False, {}, "CEP não encontrado (ViaCEP retornou erro: true)."  # IA:

    return True, data, ""  # IA:
