# Projeto de Análise de Pagamentos Imobiliários

Este projeto implementa um sistema CLI e uma API REST para análise de dados de pagamentos imobiliários, conforme as especificações do trabalho.

## Estrutura do Projeto

```
/trabalho_final
├── main.py                 # CLI principal
├── api_server.py           # Servidor FastAPI com endpoints REST
├── modules/
│   ├── populator.py        # Lógica para popular o banco de dados
│   ├── analytics.py        # Funções de análise de dados (Parte 2)
│   └── coleta/
│       └── payment_records.py # Consulta e exibe registros de pagamentos
├── domain/
│   ├── models.py           # Modelos de dados Pydantic
│   └── repositories.py     # Acesso a dados e queries SQL
├── config/
│   └── sql_connection.py   # Configuração de conexão com banco
└── sql/
    └── ddl.sql             # Script de criação das tabelas
```

## Como Executar

1. **Configurar o Ambiente**
   - Crie um arquivo `.env` na raiz do projeto com as variáveis de ambiente para o banco de dados:
     ```
     DB_USER=postgres
     DB_PASSWORD=postgres
     DB_NAME=batalha
     DB_HOST=localhost
     DB_PORT=5432
     ```

2. **Instalar Dependências**
   ```bash
   pip install -r requirements.txt
   ```

3. **Executar o Menu CLI**
   ```bash
   python main.py
   ```

   - **Opção 1**: Popula o banco de dados com dados fictícios.
   - **Opção 2**: Exibe os registros de pagamentos.
   - **Opção 3**: Inicia o servidor da API REST.

4. **Acessar a API**
   - Com o servidor rodando, acesse a documentação interativa em [http://localhost:8000/docs](http://localhost:8000/docs).
   - Os endpoints disponíveis são:
     - `/api/payments-by-property`
     - `/api/sales-by-month`
     - `/api/percentage-by-type`

