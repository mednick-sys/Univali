from domain.repositories import fetch_payment_records
from config.sql_connection import DatabaseConnection
import asyncio

async def main():
    async with await DatabaseConnection.get_connection() as conn:
        records = await fetch_payment_records()
        for record in records:
            print(record.json())

    await DatabaseConnection.close_pool()

if __name__ == '__main__':
    asyncio.run(main())
