# IA: validators.py - Validações e normalizações (Regex)
import re  # IA:
from typing import Tuple  # IA:

CPF_REGEX = re.compile(r"^(\d{11}|\d{3}\.\d{3}\.\d{3}-\d{2})$")  # IA:
EMAIL_REGEX = re.compile(r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$")  # IA:
CEP_REGEX = re.compile(r"^(\d{8}|\d{5}-\d{3})$")  # IA:


def only_digits(value: str) -> str:  # IA:
    return re.sub(r"\D", "", value or "")  # IA:


def normalize_cpf(cpf: str) -> str:  # IA:
    return only_digits(cpf)  # IA:


def normalize_cep(cep: str) -> str:  # IA:
    return only_digits(cep)  # IA:


def validate_required(nome: str, cpf: str, email: str, cep: str) -> Tuple[bool, str]:  # IA:
    if not (nome or "").strip():  # IA:
        return False, "Nome é obrigatório."  # IA:
    if not (cpf or "").strip():  # IA:
        return False, "CPF é obrigatório."  # IA:
    if not (email or "").strip():  # IA:
        return False, "E-mail é obrigatório."  # IA:
    if not (cep or "").strip():  # IA:
        return False, "CEP é obrigatório."  # IA:
    return True, ""  # IA:


def validate_cpf_email(cpf: str, email: str) -> Tuple[bool, str]:  # IA:
    if not CPF_REGEX.match((cpf or "").strip()):  # IA:
        return False, "CPF inválido. Use 11 dígitos ou 000.000.000-00."  # IA:
    if not EMAIL_REGEX.match((email or "").strip()):  # IA:
        return False, "E-mail inválido."  # IA:
    return True, ""  # IA:


def validate_cep(cep: str) -> Tuple[bool, str]:  # IA:
    if not CEP_REGEX.match((cep or "").strip()):  # IA:
        return False, "CEP inválido. Use 8 dígitos ou 00000-000."  # IA:
    return True, ""  # IA:
