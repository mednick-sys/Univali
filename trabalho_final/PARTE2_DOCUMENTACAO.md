# Documentação Técnica - Parte 2 do Trabalho

**Autor**: Manus AI  
**Data**: 04 de outubro de 2025

## Introdução

Este documento apresenta a implementação da **Parte 2** do trabalho de análise de pagamentos imobiliários. A partir da estrutura de dados criada na Parte 1, foram desenvolvidas três funções de análise que retornam dados em formato JSON através de endpoints REST.

## Implementação das Funções Solicitadas

### Função A: Pagamentos por Imóvel

A primeira função implementada retorna uma lista com o ID de cada imóvel e sua respectiva soma de todos os pagamentos. Esta funcionalidade foi desenvolvida no módulo `modules/analytics.py` através do método `get_payments_by_property()`.

```python
async def get_payments_by_property() -> List[Dict]:
    query = """
        SELECT 
            p.property_id,
            SUM(p.amount) as total_payments
        FROM real_estate.payment p
        GROUP BY p.property_id
        ORDER BY p.property_id
    """
```

A consulta SQL utiliza a função `SUM()` para agregar todos os valores de pagamentos por propriedade, agrupando os resultados pelo `property_id`. O resultado é formatado como uma lista de dicionários contendo o identificador da propriedade e o valor total acumulado.

### Função B: Vendas por Mês/Ano

A segunda função retorna uma lista com cada mês/ano e o total de vendas ocorridas no período. A implementação utiliza a função PostgreSQL `TO_CHAR()` para formatar as datas no padrão MM/YYYY.

```python
async def get_sales_by_month() -> List[Dict]:
    query = """
        SELECT 
            TO_CHAR(p.payment_date, 'MM/YYYY') as month_year,
            SUM(p.amount) as total_sales
        FROM real_estate.payment p
        GROUP BY TO_CHAR(p.payment_date, 'MM/YYYY'), DATE_TRUNC('month', p.payment_date)
        ORDER BY DATE_TRUNC('month', p.payment_date)
    """
```

A consulta agrupa os pagamentos por mês e ano, somando os valores para cada período. A função `DATE_TRUNC('month', p.payment_date)` é utilizada na ordenação para garantir que os resultados sejam apresentados em ordem cronológica.

### Função C: Percentual por Tipo de Imóvel

A terceira função calcula o percentual de vendas (quantitativas) para cada tipo de imóvel considerando toda a série histórica. Esta implementação utiliza uma Common Table Expression (CTE) para otimizar o cálculo dos percentuais.

```python
async def get_percentage_by_property_type() -> List[Dict]:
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
```

A consulta realiza JOINs entre as tabelas `payment`, `property` e `property_type` para obter os tipos de imóveis associados a cada pagamento. O cálculo percentual é realizado dividindo a contagem de vendas por tipo pelo total geral de vendas, multiplicado por 100.

## Servidor REST com FastAPI

Para atender ao requisito de disponibilizar as funções através de endpoints REST/GET, foi desenvolvido um servidor web utilizando o framework FastAPI. O servidor está implementado no arquivo `api_server.py` e oferece os seguintes endpoints:

| Endpoint | Descrição | Função Correspondente |
|----------|-----------|----------------------|
| `/api/payments-by-property` | Retorna pagamentos agrupados por imóvel | Função A |
| `/api/sales-by-month` | Retorna vendas agrupadas por mês/ano | Função B |
| `/api/percentage-by-type` | Retorna percentuais por tipo de imóvel | Função C |

### Configuração do Servidor

O servidor FastAPI foi configurado com middleware CORS para permitir requisições de qualquer origem, facilitando o teste e integração com aplicações frontend. A documentação interativa está disponível automaticamente através do endpoint `/docs`.

```python
app = FastAPI(
    title="Real Estate Payment Analytics API",
    description="API REST para análise de dados de pagamentos imobiliários - Parte 2 do Trabalho",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Tratamento de Erros

Todos os endpoints implementam tratamento de exceções utilizando `HTTPException` do FastAPI, garantindo que erros sejam retornados com códigos de status HTTP apropriados e mensagens descritivas.

## Integração com o Sistema Existente

A nova funcionalidade foi integrada ao menu CLI existente através da adição de uma terceira opção que inicia o servidor da API. Esta integração mantém a coesão do sistema permitindo que o usuário acesse tanto as funcionalidades originais quanto as novas análises através de uma única interface.

```python
print("3 - Iniciar servidor de análise (API)")
```

## Estrutura de Resposta JSON

Todos os endpoints retornam dados estruturados seguindo um padrão consistente que inclui indicadores de sucesso, dados solicitados e metadados relevantes:

```json
{
    "success": true,
    "data": [...],
    "total_properties": 8
}
```

Esta estrutura facilita o consumo da API por aplicações cliente e fornece informações adicionais úteis para validação e depuração.

## Considerações Técnicas

A implementação utiliza programação assíncrona com `asyncio` e `asyncpg` para otimizar o desempenho das consultas ao banco de dados. O padrão Singleton implementado na classe `DatabaseConnection` garante o uso eficiente do pool de conexões, evitando overhead desnecessário.

As consultas SQL foram otimizadas para minimizar o número de operações no banco de dados, utilizando agregações e JOINs eficientes. O uso de CTEs na função C melhora a legibilidade do código e permite reutilização de subconsultas.

## Conclusão

A Parte 2 do trabalho foi implementada com sucesso, atendendo a todos os requisitos especificados. As três funções de análise fornecem insights valiosos sobre os dados de pagamentos imobiliários, enquanto a API REST permite fácil integração com outras aplicações e sistemas.
