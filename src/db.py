# IA: db.py - Camada SQLite (CRUD) + criação de pasta data/
import os  # IA:
import sqlite3  # IA:
from typing import Any, Dict, List, Optional  # IA:

DB_PATH_DEFAULT = "data/app.db"  # IA:


def ensure_data_dir(db_path: str) -> None:  # IA:
    base_dir = os.path.dirname(db_path)  # IA:
    if base_dir:  # IA:
        os.makedirs(base_dir, exist_ok=True)  # IA:


def get_conn(db_path: str = DB_PATH_DEFAULT) -> sqlite3.Connection:  # IA:
    ensure_data_dir(db_path)  # IA:
    conn = sqlite3.connect(db_path)  # IA:
    conn.row_factory = sqlite3.Row  # IA:
    return conn  # IA:


def init_db(db_path: str = DB_PATH_DEFAULT) -> None:  # IA:
    ensure_data_dir(db_path)  # IA:
    with get_conn(db_path) as conn:  # IA:
        conn.execute(  # IA:
            """
            CREATE TABLE IF NOT EXISTS clientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                cpf TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL,
                telefone TEXT,
                cep TEXT NOT NULL,
                logradouro TEXT,
                bairro TEXT,
                cidade TEXT,
                uf TEXT,
                numero TEXT,
                complemento TEXT
            );
            """
        )  # IA:
        conn.execute("CREATE INDEX IF NOT EXISTS idx_clientes_cep ON clientes(cep);")  # IA:
        conn.commit()  # IA:


def create_cliente(data: Dict[str, Any], db_path: str = DB_PATH_DEFAULT) -> int:  # IA:
    with get_conn(db_path) as conn:  # IA:
        cur = conn.execute(  # IA:
            """
            INSERT INTO clientes
            (nome, cpf, email, telefone, cep, logradouro, bairro, cidade, uf, numero, complemento)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
            """,
            (
                data.get("nome"),
                data.get("cpf"),
                data.get("email"),
                data.get("telefone"),
                data.get("cep"),
                data.get("logradouro"),
                data.get("bairro"),
                data.get("cidade"),
                data.get("uf"),
                data.get("numero"),
                data.get("complemento"),
            ),
        )  # IA:
        conn.commit()  # IA:
        return int(cur.lastrowid)  # IA:


def list_clientes(db_path: str = DB_PATH_DEFAULT) -> List[Dict[str, Any]]:  # IA:
    with get_conn(db_path) as conn:  # IA:
        rows = conn.execute(  # IA:
            """
            SELECT id, nome, cpf, email, telefone, cep, logradouro, bairro, cidade, uf, numero, complemento
            FROM clientes
            ORDER BY id DESC;
            """
        ).fetchall()  # IA:
        return [dict(r) for r in rows]  # IA:


def get_cliente_by_id(cliente_id: int, db_path: str = DB_PATH_DEFAULT) -> Optional[Dict[str, Any]]:  # IA:
    with get_conn(db_path) as conn:  # IA:
        row = conn.execute(  # IA:
            """
            SELECT id, nome, cpf, email, telefone, cep, logradouro, bairro, cidade, uf, numero, complemento
            FROM clientes
            WHERE id = ?;
            """,
            (cliente_id,),
        ).fetchone()  # IA:
        return dict(row) if row else None  # IA:


def update_cliente(cliente_id: int, data: Dict[str, Any], db_path: str = DB_PATH_DEFAULT) -> None:  # IA:
    with get_conn(db_path) as conn:  # IA:
        conn.execute(  # IA:
            """
            UPDATE clientes
            SET nome = ?, cpf = ?, email = ?, telefone = ?, cep = ?, logradouro = ?, bairro = ?, cidade = ?, uf = ?, numero = ?, complemento = ?
            WHERE id = ?;
            """,
            (
                data.get("nome"),
                data.get("cpf"),
                data.get("email"),
                data.get("telefone"),
                data.get("cep"),
                data.get("logradouro"),
                data.get("bairro"),
                data.get("cidade"),
                data.get("uf"),
                data.get("numero"),
                data.get("complemento"),
                cliente_id,
            ),
        )  # IA:
        conn.commit()  # IA:


def delete_cliente(cliente_id: int, db_path: str = DB_PATH_DEFAULT) -> None:  # IA:
    with get_conn(db_path) as conn:  # IA:
        conn.execute("DELETE FROM clientes WHERE id = ?;", (cliente_id,))  # IA:
        conn.commit()  # IA: