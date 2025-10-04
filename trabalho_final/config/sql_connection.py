# Configuração de conexão assíncrona com PostgreSQL usando asyncpg
# Implementa pool singleton para otimizar conexões

import asyncpg
import os

class DatabaseConnection:
    """
    Gerencia pool de conexões com o banco de dados.
    Singleton: mantém um único pool durante toda a aplicação.
    """

    _pool = None

    @classmethod
    async def init_pool(cls):
        """
        Inicializa o pool de conexões se ainda não existir.
        Configura tamanho mínimo e máximo de conexões simultâneas.
        """
        if cls._pool is None:
            cls._pool = await asyncpg.create_pool(
                user=os.getenv('DB_USER', 'postgres'),
                password=os.getenv('DB_PASSWORD', 'postgres'),
                database=os.getenv('DB_NAME', 'batalha'),
                host=os.getenv('DB_HOST', 'localhost'),
                port=int(os.getenv('DB_PORT', '5432')),
                min_size=1,
                max_size=10
            )

    @classmethod
    async def get_connection(cls):
        """
        Retorna uma conexão do pool.
        Usar com 'async with' para liberar a conexão automaticamente.
        """
        if cls._pool is None:
            await cls.init_pool()
        return cls._pool.acquire()

    @classmethod
    async def close_pool(cls):
        """
        Fecha o pool e libera recursos.
        Deve ser chamado ao encerrar a aplicação.
        """
        if cls._pool:
            await cls._pool.close()
            cls._pool = None
