from config.sql_connection import DatabaseConnection
from datetime import datetime, timedelta
from faker import Faker
import asyncio
import random

PROPERTY_TYPES = ['Apartamento','Casa','Terreno','Sala Comercial','Galpão']

class DataPopulator:
    """
    Popula dinamicamente as tabelas property_type, property e payment
    com dados fake, garantindo cobertura mínima de registros
    """

    def __init__(self):
        self.faker = Faker('pt_BR')

    async def reset(self, conn):
        """
        Limpa todas as tabelas relacionadas e reinicia os IDs
        """
        await conn.execute(
            "TRUNCATE real_estate.payment, real_estate.property, real_estate.property_type "
            "RESTART IDENTITY CASCADE"
        )

    async def insert_property_types(self, conn):
        """
        Insere tipos de imóveis definidos em PROPERTY_TYPES
        Retorna dict {nome_tipo: id}
        """
        type_ids = {}
        for name in PROPERTY_TYPES:
            row = await conn.fetchrow(
                "INSERT INTO real_estate.property_type (name, description) "
                "VALUES ($1, $2) RETURNING id",
                name, f'Descrição de {name}'
            )
            type_ids[name] = row['id']
        return type_ids

    async def insert_properties(self, conn, type_ids):
        """
        Cria 8 imóveis aleatórios, atribuindo tipo e endereço
        Retorna lista de ids dos imóveis
        """
        property_ids = []
        for i in range(8):
            code = f'IMV-{1000+i}'
            title = self.faker.sentence(nb_words=3)
            description = self.faker.text(max_nb_chars=50)
            selected_type = random.choice(list(type_ids.keys()))
            row = await conn.fetchrow(
                "INSERT INTO real_estate.property (code, title, description, property_type_id, address) "
                "VALUES ($1,$2,$3,$4,$5) RETURNING id",
                code, title, description, type_ids[selected_type], self.faker.address()
            )
            property_ids.append(row['id'])
        return property_ids

    async def insert_payments(self, conn, property_ids):
        """
        Insere pagamentos dinâmicos para os imóveis.
        Garante pelo menos 5 meses diferentes.
        """
        base_date = datetime(2023,8,1)
        months = [base_date + timedelta(days=30*i) for i in range(6)]
        count = 0

        for month in months:
            for _ in range(random.randint(4,6)):
                date = self.faker.date_between(start_date=month, end_date=month + timedelta(days=25))
                amount = round(random.uniform(2000,15000),2)
                property_id = random.choice(property_ids)
                await conn.execute(
                    "INSERT INTO real_estate.payment (payment_date, amount, property_id, notes) "
                    "VALUES ($1,$2,$3,$4)",
                    date, amount, property_id, self.faker.sentence(nb_words=5)
                )
                count +=1
        return count

    async def run(self):
        """
        Executa todo o fluxo: reset, inserir tipos, imóveis e pagamentos
        """
        async with await DatabaseConnection.get_connection() as conn:
            await self.reset(conn)
            type_ids = await self.insert_property_types(conn)
            property_ids = await self.insert_properties(conn, type_ids)
            payment_count = await self.insert_payments(conn, property_ids)
            print(f'População completa: {len(type_ids)} tipos, {len(property_ids)} imóveis, {payment_count} pagamentos')


async def main():
    """
    Entry point para executar a população via CLI
    """
    populator = DataPopulator()
    await populator.run()
    await DatabaseConnection.close_pool()

if __name__ == '__main__':
    asyncio.run(main())
