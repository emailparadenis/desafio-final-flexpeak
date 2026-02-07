# IA: app.py - Interface Flet + CRUD SQLite + ViaCEP + Export Excel
import sqlite3  # IA:
from typing import Optional, Dict, Any, List  # IA:

import flet as ft  # IA:

from db import init_db, create_cliente, list_clientes, get_cliente_by_id, update_cliente, delete_cliente  # IA:
from validators import validate_required, validate_cpf_email, validate_cep, normalize_cpf, normalize_cep  # IA:
from viacep import buscar_endereco_por_cep  # IA:
from excel_export import export_clientes_to_excel  # IA:

DB_PATH = "data/app.db"  # IA:
XLSX_PATH = "data/clientes.xlsx"  # IA:


def main(page: ft.Page) -> None:  # IA:
    page.title = "Cadastro de Clientes - Flet"  # IA:
    page.padding = 20  # IA:
    page.scroll = ft.ScrollMode.AUTO  # IA:

    init_db(DB_PATH)  # IA:

    selecionado_id: Optional[int] = None  # IA:

    # IA: Campos
    tf_nome = ft.TextField(label="Nome*", width=360)  # IA:
    tf_cpf = ft.TextField(label="CPF*", width=200)  # IA:
    tf_email = ft.TextField(label="E-mail*", width=360)  # IA:
    tf_telefone = ft.TextField(label="Telefone", width=200)  # IA:

    tf_cep = ft.TextField(label="CEP*", width=160)  # IA:
    tf_logradouro = ft.TextField(label="Logradouro", width=360, read_only=False)  # IA:
    tf_bairro = ft.TextField(label="Bairro", width=260, read_only=False)  # IA:
    tf_cidade = ft.TextField(label="Cidade", width=260, read_only=False)  # IA:
    tf_uf = ft.TextField(label="UF", width=80, read_only=False)  # IA:
    tf_numero = ft.TextField(label="Número", width=120)  # IA:
    tf_complemento = ft.TextField(label="Complemento", width=260)  # IA:

    msg = ft.Text(value="", selectable=True)  # IA:

    # IA: Botões (conforme desafio)
    btn_buscar_cep = ft.ElevatedButton("Buscar CEP")  # IA:
    btn_salvar = ft.ElevatedButton("Salvar")  # IA:
    btn_atualizar = ft.ElevatedButton("Atualizar", visible=False)  # IA:
    btn_excluir = ft.OutlinedButton("Excluir selecionado", disabled=True)  # IA:
    btn_limpar = ft.OutlinedButton("Limpar")  # IA:

    # IA: DataTable (sem checkbox; clique pela célula)
    dt = ft.DataTable(  # IA:
        show_checkbox_column=False,  # IA:
        columns=[  # IA:
            ft.DataColumn(ft.Text("ID")),  # IA:
            ft.DataColumn(ft.Text("Nome")),  # IA:
            ft.DataColumn(ft.Text("CPF")),  # IA:
            ft.DataColumn(ft.Text("CEP")),  # IA:
            ft.DataColumn(ft.Text("Cidade/UF")),  # IA:
        ],
        rows=[],  # IA:
        heading_row_height=42,  # IA:
        data_row_min_height=40,  # IA:
        data_row_max_height=52,  # IA:
    )

    # IA: Helpers
    def set_msg(text: str, color: str = ft.Colors.BLACK) -> None:  # IA:
        msg.value = text  # IA:
        msg.color = color  # IA:

    def limpar_campos() -> None:  # IA:
        tf_nome.value = ""  # IA:
        tf_cpf.value = ""  # IA:
        tf_email.value = ""  # IA:
        tf_telefone.value = ""  # IA:
        tf_cep.value = ""  # IA:
        tf_logradouro.value = ""  # IA:
        tf_bairro.value = ""  # IA:
        tf_cidade.value = ""  # IA:
        tf_uf.value = ""  # IA:
        tf_numero.value = ""  # IA:
        tf_complemento.value = ""  # IA:

    def get_form_data_normalized() -> Dict[str, Any]:  # IA:
        return {  # IA:
            "nome": (tf_nome.value or "").strip(),  # IA:
            "cpf": normalize_cpf(tf_cpf.value or ""),  # IA:
            "email": (tf_email.value or "").strip(),  # IA:
            "telefone": (tf_telefone.value or "").strip(),  # IA:
            "cep": normalize_cep(tf_cep.value or ""),  # IA:
            "logradouro": (tf_logradouro.value or "").strip(),  # IA:
            "bairro": (tf_bairro.value or "").strip(),  # IA:
            "cidade": (tf_cidade.value or "").strip(),  # IA:
            "uf": (tf_uf.value or "").strip().upper(),  # IA:
            "numero": (tf_numero.value or "").strip(),  # IA:
            "complemento": (tf_complemento.value or "").strip(),  # IA:
        }

    def preencher_form(data: Dict[str, Any]) -> None:  # IA:
        tf_nome.value = data.get("nome", "") or ""  # IA:
        tf_cpf.value = data.get("cpf", "") or ""  # IA:
        tf_email.value = data.get("email", "") or ""  # IA:
        tf_telefone.value = data.get("telefone", "") or ""  # IA:
        tf_cep.value = data.get("cep", "") or ""  # IA:
        tf_logradouro.value = data.get("logradouro", "") or ""  # IA:
        tf_bairro.value = data.get("bairro", "") or ""  # IA:
        tf_cidade.value = data.get("cidade", "") or ""  # IA:
        tf_uf.value = data.get("uf", "") or ""  # IA:
        tf_numero.value = data.get("numero", "") or ""  # IA:
        tf_complemento.value = data.get("complemento", "") or ""  # IA:

    def set_edit_mode(cliente_id: Optional[int]) -> None:  # IA:
        nonlocal selecionado_id  # IA:
        selecionado_id = cliente_id  # IA:
        is_edit = selecionado_id is not None  # IA:
        btn_excluir.disabled = not is_edit  # IA:
        btn_atualizar.visible = is_edit  # IA:
        page.update()  # IA:

    def exportar_excel_com_db() -> None:  # IA:
        registros = list_clientes(DB_PATH)  # IA:
        export_clientes_to_excel(registros, XLSX_PATH)  # IA:

    # IA: Seleção (clique na linha/célula)
    def selecionar_linha(cliente_id: int) -> None:  # IA:
        data = get_cliente_by_id(cliente_id, DB_PATH)  # IA:
        if not data:  # IA:
            set_msg("Registro não encontrado.", ft.Colors.RED)  # IA:
            set_edit_mode(None)  # IA:
            render_table()  # IA:
            page.update()  # IA:
            return  # IA:

        preencher_form(data)  # IA:
        set_edit_mode(cliente_id)  # IA:
        set_msg(f"Editando registro #{cliente_id}.", ft.Colors.BLUE)  # IA:
        render_table()  # IA:
        page.update()  # IA:

    # IA: Renderiza DataTable
    def render_table() -> None:  # IA:
        registros = list_clientes(DB_PATH)  # IA:
        rows: List[ft.DataRow] = []  # IA:

        for r in registros:  # IA:
            rid = int(r["id"])  # IA:
            selected = (selecionado_id == rid)  # IA:
            cidade_uf = f"{(r.get('cidade') or '')}/{(r.get('uf') or '')}"  # IA:

            def on_click(_e, _rid=rid):  # IA:
                selecionar_linha(_rid)  # IA:

            # IA: Deixa toda a linha "clicável" via DataCell(on_tap=...)
            row = ft.DataRow(  # IA:
                color=ft.Colors.BLUE_50 if selected else None,  # IA:
                cells=[  # IA:
                    ft.DataCell(ft.Text(str(rid)), on_tap=on_click),  # IA:
                    ft.DataCell(ft.Text(r.get("nome", "") or ""), on_tap=on_click),  # IA:
                    ft.DataCell(ft.Text(r.get("cpf", "") or ""), on_tap=on_click),  # IA:
                    ft.DataCell(ft.Text(r.get("cep", "") or ""), on_tap=on_click),  # IA:
                    ft.DataCell(ft.Text(cidade_uf), on_tap=on_click),  # IA:
                ],
            )
            rows.append(row)  # IA:

        dt.rows = rows  # IA:

    # IA: Ações
    def on_buscar_cep(e) -> None:  # IA:
        cep_raw = (tf_cep.value or "").strip()  # IA:
        ok_cep, err_cep = validate_cep(cep_raw)  # IA:
        if not ok_cep:  # IA:
            set_msg(err_cep, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        cep_digits = normalize_cep(cep_raw)  # IA:
        ok, payload, err = buscar_endereco_por_cep(cep_digits)  # IA:
        if not ok:  # IA:
            set_msg(err, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        tf_logradouro.value = payload.get("logradouro", "") or ""  # IA:
        tf_bairro.value = payload.get("bairro", "") or ""  # IA:
        tf_cidade.value = payload.get("localidade", "") or ""  # IA:
        tf_uf.value = (payload.get("uf", "") or "").upper()  # IA:
        set_msg("Endereço preenchido pelo ViaCEP.", ft.Colors.GREEN)  # IA:
        page.update()  # IA:

    def on_salvar(e) -> None:  # IA:
        data = get_form_data_normalized()  # IA:

        ok_req, err_req = validate_required(data["nome"], tf_cpf.value or "", data["email"], tf_cep.value or "")  # IA:
        if not ok_req:  # IA:
            set_msg(err_req, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        ok_ce, err_ce = validate_cep(tf_cep.value or "")  # IA:
        if not ok_ce:  # IA:
            set_msg(err_ce, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        ok_fmt, err_fmt = validate_cpf_email(tf_cpf.value or "", data["email"])  # IA:
        if not ok_fmt:  # IA:
            set_msg(err_fmt, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        try:  # IA:
            new_id = create_cliente(data, DB_PATH)  # IA:
        except sqlite3.IntegrityError:  # IA:
            set_msg("CPF já cadastrado (UNIQUE).", ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:
        except Exception:  # IA:
            set_msg("Erro inesperado ao salvar.", ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        # IA: Export automático para Excel
        try:  # IA:
            exportar_excel_com_db()  # IA:
        except Exception:  # IA:
            set_msg(f"Salvou no SQLite (ID #{new_id}), mas falhou ao exportar Excel.", ft.Colors.ORANGE)  # IA:
            page.update()  # IA:

        limpar_campos()  # IA:
        set_edit_mode(None)  # IA:
        render_table()  # IA:
        set_msg(f"Cliente criado com ID #{new_id}.", ft.Colors.GREEN)  # IA:
        page.update()  # IA:

    def on_atualizar(e) -> None:  # IA:
        nonlocal selecionado_id  # IA:
        if selecionado_id is None:  # IA:
            set_msg("Selecione um registro para atualizar.", ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        data = get_form_data_normalized()  # IA:

        ok_req, err_req = validate_required(data["nome"], tf_cpf.value or "", data["email"], tf_cep.value or "")  # IA:
        if not ok_req:  # IA:
            set_msg(err_req, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        ok_ce, err_ce = validate_cep(tf_cep.value or "")  # IA:
        if not ok_ce:  # IA:
            set_msg(err_ce, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        ok_fmt, err_fmt = validate_cpf_email(tf_cpf.value or "", data["email"])  # IA:
        if not ok_fmt:  # IA:
            set_msg(err_fmt, ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        try:  # IA:
            update_cliente(selecionado_id, data, DB_PATH)  # IA:
        except sqlite3.IntegrityError:  # IA:
            set_msg("CPF já cadastrado (UNIQUE).", ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:
        except Exception:  # IA:
            set_msg("Erro inesperado ao atualizar.", ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        # IA: Export automático para Excel
        try:  # IA:
            exportar_excel_com_db()  # IA:
        except Exception:  # IA:
            set_msg("Atualizou no SQLite, mas falhou ao exportar Excel.", ft.Colors.ORANGE)  # IA:

        set_msg(f"Registro #{selecionado_id} atualizado.", ft.Colors.GREEN)  # IA:
        limpar_campos()  # IA:
        set_edit_mode(None)  # IA:
        render_table()  # IA:
        page.update()  # IA:

    def on_excluir(e) -> None:  # IA:
        nonlocal selecionado_id  # IA:
        if selecionado_id is None:  # IA:
            return  # IA:

        try:  # IA:
            delete_cliente(selecionado_id, DB_PATH)  # IA:
        except Exception:  # IA:
            set_msg("Erro ao excluir.", ft.Colors.RED)  # IA:
            page.update()  # IA:
            return  # IA:

        # IA: Export automático para Excel
        try:  # IA:
            exportar_excel_com_db()  # IA:
        except Exception:  # IA:
            set_msg("Excluiu no SQLite, mas falhou ao exportar Excel.", ft.Colors.ORANGE)  # IA:

        set_msg(f"Registro #{selecionado_id} excluído.", ft.Colors.ORANGE)  # IA:
        selecionado_id = None  # IA:
        limpar_campos()  # IA:
        set_edit_mode(None)  # IA:
        render_table()  # IA:
        page.update()  # IA:

    def on_limpar(e) -> None:  # IA:
        limpar_campos()  # IA:
        set_edit_mode(None)  # IA:
        render_table()  # IA:
        set_msg("Formulário limpo.", ft.Colors.BLACK)  # IA:
        page.update()  # IA:

    # IA: Bind eventos
    btn_buscar_cep.on_click = on_buscar_cep  # IA:
    btn_salvar.on_click = on_salvar  # IA:
    btn_atualizar.on_click = on_atualizar  # IA:
    btn_excluir.on_click = on_excluir  # IA:
    btn_limpar.on_click = on_limpar  # IA:

    # IA: Layout
    page.add(  # IA:
        ft.Text("Cadastro de Clientes", size=20, weight=ft.FontWeight.BOLD),  # IA:
        ft.Text("Campos com * são obrigatórios. Clique em uma linha para editar."),  # IA:
        ft.Divider(),  # IA:
        ft.Row([tf_nome, tf_cpf, tf_email], wrap=True, spacing=10, run_spacing=10),  # IA:
        ft.Row([tf_telefone, tf_cep, btn_buscar_cep], wrap=True, spacing=10, run_spacing=10),  # IA:
        ft.Row([tf_logradouro, tf_numero, tf_complemento], wrap=True, spacing=10, run_spacing=10),  # IA:
        ft.Row([tf_bairro, tf_cidade, tf_uf], wrap=True, spacing=10, run_spacing=10),  # IA:
        ft.Row([btn_salvar, btn_atualizar, btn_excluir, btn_limpar], wrap=True, spacing=10),  # IA:
        msg,  # IA:
        ft.Divider(),  # IA:
        ft.Text("Lista de clientes", weight=ft.FontWeight.BOLD),  # IA:
        dt,  # IA:
    )

    # IA: Render inicial + export inicial (opcional)
    render_table()  # IA:
    try:  # IA:
        exportar_excel_com_db()  # IA:
    except Exception:  # IA:
        pass  # IA:
    page.update()  # IA:


if __name__ == "__main__":  # IA:
    ft.app(target=main)  # IA:
