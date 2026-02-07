# IA: excel_export.py - Exportação do SQLite para Excel (openpyxl)
import os  # IA:
from typing import List, Dict, Any  # IA:

from openpyxl import Workbook  # IA:
from openpyxl.utils import get_column_letter  # IA:


def ensure_parent_dir(path: str) -> None:  # IA:
    parent = os.path.dirname(path)  # IA:
    if parent:  # IA:
        os.makedirs(parent, exist_ok=True)  # IA:


def export_clientes_to_excel(registros: List[Dict[str, Any]], xlsx_path: str) -> None:  # IA:
    """
    Exporta uma lista de dicts (clientes) para um .xlsx.
    """  # IA:
    ensure_parent_dir(xlsx_path)  # IA:

    wb = Workbook()  # IA:
    ws = wb.active  # IA:
    ws.title = "clientes"  # IA:

    headers = [  # IA:
        "id", "nome", "cpf", "email", "telefone", "cep",
        "logradouro", "bairro", "cidade", "uf", "numero", "complemento"
    ]  # IA:
    ws.append(headers)  # IA:

    for r in registros:  # IA:
        ws.append([r.get(h, "") for h in headers])  # IA:

    # IA: Ajuste simples de largura das colunas
    for col_idx, header in enumerate(headers, start=1):  # IA:
        max_len = len(str(header))  # IA:
        for row in ws.iter_rows(min_row=2, min_col=col_idx, max_col=col_idx):  # IA:
            val = row[0].value  # IA:
            if val is not None:  # IA:
                max_len = max(max_len, len(str(val)))  # IA:
        ws.column_dimensions[get_column_letter(col_idx)].width = min(max_len + 2, 50)  # IA:

    wb.save(xlsx_path)  # IA:
