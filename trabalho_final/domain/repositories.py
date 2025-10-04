from config.sql_connection import DatabaseConnection
from domain.models import PaymentRecord
from pydantic import TypeAdapter
from typing import List
import os

QUERY_FILE = os.path.join('sql', 'ddl.sql')  # referência para professor

async def fetch_payment_records() -> List[PaymentRecord]:
    """
    Executa query que retorna todos os pagamentos com dados do imóvel e tipo.
    Faz JOIN entre as tabelas payment, property e property_type.
    Ordena pelo pagamento e id.
    Retorna lista de PaymentRecord (Pydantic).
    """
    pool = await DatabaseConnection.get_connection()

    query = """
        SELECT
            p.id AS id_venda,
            p.payment_date AS data_do_pagamento,
            p.amount AS valor_do_pagamento,
            pr.code AS codigo_imovel,
            pr.title AS descricao_imovel,
            pt.name AS tipo_imovel
        FROM real_estate.payment p
        JOIN real_estate.property pr ON pr.id = p.property_id
        JOIN real_estate.property_type pt ON pt.id = pr.property_type_id
        ORDER BY p.payment_date, p.id
    """

    async with pool as conn:
        rows = await conn.fetch(query)

        # Converte cada row para dict e depois valida com Pydantic v2
        results = [
            {
                'id_venda': row['id_venda'],
                'data_do_pagamento': row['data_do_pagamento'],
                'valor_do_pagamento': row['valor_do_pagamento'],
                'codigo_imovel': row['codigo_imovel'],
                'descricao_imovel': row['descricao_imovel'],
                'tipo_imovel': row['tipo_imovel'],
            }
            for row in rows
        ]

        adapter = TypeAdapter(List[PaymentRecord])
        return adapter.validate_python(results)
