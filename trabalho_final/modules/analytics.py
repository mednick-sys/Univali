from config.sql_connection import DatabaseConnection
from typing import Dict, List
from decimal import Decimal
import asyncio

class PaymentAnalytics:
    """
    Módulo de análise de dados de pagamentos para a Parte 2 do trabalho.
    Implementa as três funções solicitadas:
    a. Soma de pagamentos por imóvel
    b. Total de vendas por mês/ano
    c. Percentual de vendas por tipo de imóvel
    """

    @staticmethod
    async def get_payments_by_property() -> List[Dict]:
        """
        Implementa item 'a': Retorna lista com id de cada imóvel e soma de pagamentos
        Formato: [{"property_id": 18, "total_payments": 7000}, ...]
        """
        pool = await DatabaseConnection.get_connection()
        
        query = """
            SELECT 
                p.property_id,
                SUM(p.amount) as total_payments
            FROM real_estate.payment p
            GROUP BY p.property_id
            ORDER BY p.property_id
        """
        
        async with pool as conn:
            rows = await conn.fetch(query)
            
            return [
                {
                    "property_id": row['property_id'],
                    "total_payments": float(row['total_payments'])
                }
                for row in rows
            ]

    @staticmethod
    async def get_sales_by_month() -> List[Dict]:
        """
        Implementa item 'b': Retorna lista com mês/ano e total de vendas
        Formato: [{"month_year": "11/2022", "total_sales": 23000}, ...]
        """
        pool = await DatabaseConnection.get_connection()
        
        query = """
            SELECT 
                TO_CHAR(p.payment_date, 'MM/YYYY') as month_year,
                SUM(p.amount) as total_sales
            FROM real_estate.payment p
            GROUP BY TO_CHAR(p.payment_date, 'MM/YYYY'), DATE_TRUNC('month', p.payment_date)
            ORDER BY DATE_TRUNC('month', p.payment_date)
        """
        
        async with pool as conn:
            rows = await conn.fetch(query)
            
            return [
                {
                    "month_year": row['month_year'],
                    "total_sales": float(row['total_sales'])
                }
                for row in rows
            ]

    @staticmethod
    async def get_percentage_by_property_type() -> List[Dict]:
        """
        Implementa item 'c': Retorna lista com tipo de imóvel e percentual de vendas
        Formato: [{"property_type": "Apartamento", "percentage": 50.0}, ...]
        """
        pool = await DatabaseConnection.get_connection()
        
        query = """
            WITH property_type_counts AS (
                SELECT 
                    pt.name as property_type,
                    COUNT(p.id) as sales_count
                FROM real_estate.payment p
                JOIN real_estate.property pr ON pr.id = p.property_id
                JOIN real_estate.property_type pt ON pt.id = pr.property_type_id
                GROUP BY pt.name
            ),
            total_sales AS (
                SELECT COUNT(*) as total_count
                FROM real_estate.payment
            )
            SELECT 
                ptc.property_type,
                ptc.sales_count,
                ROUND((ptc.sales_count * 100.0 / ts.total_count), 2) as percentage
            FROM property_type_counts ptc
            CROSS JOIN total_sales ts
            ORDER BY ptc.sales_count DESC
        """
        
        async with pool as conn:
            rows = await conn.fetch(query)
            
            return [
                {
                    "property_type": row['property_type'],
                    "sales_count": row['sales_count'],
                    "percentage": float(row['percentage'])
                }
                for row in rows
            ]

async def test_analytics():
    """
    Função de teste para verificar se as análises estão funcionando
    """
    print("=== TESTE DAS FUNÇÕES DE ANÁLISE ===\n")
    
    print("1. Pagamentos por Imóvel:")
    payments_by_property = await PaymentAnalytics.get_payments_by_property()
    for item in payments_by_property:
        print(f"   Imóvel {item['property_id']}: R$ {item['total_payments']:.2f}")
    
    print("\n2. Vendas por Mês:")
    sales_by_month = await PaymentAnalytics.get_sales_by_month()
    for item in sales_by_month:
        print(f"   {item['month_year']}: R$ {item['total_sales']:.2f}")
    
    print("\n3. Percentual por Tipo de Imóvel:")
    percentage_by_type = await PaymentAnalytics.get_percentage_by_property_type()
    for item in percentage_by_type:
        print(f"   {item['property_type']}: {item['percentage']:.2f}% ({item['sales_count']} vendas)")
    
    await DatabaseConnection.close_pool()

if __name__ == '__main__':
    asyncio.run(test_analytics())
