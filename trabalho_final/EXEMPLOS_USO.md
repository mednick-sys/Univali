# Exemplos de Uso da API - Parte 2

## Como Testar os Endpoints

### 1. Iniciar o Sistema

```bash
# 1. Popular o banco de dados
python main.py
# Escolha opção 1 para popular o banco

# 2. Iniciar o servidor da API
python main.py
# Escolha opção 3 para iniciar a API
```

### 2. Testar os Endpoints

Com o servidor rodando em `http://localhost:8000`, você pode testar os endpoints:

#### Endpoint A: Pagamentos por Imóvel
```bash
curl http://localhost:8000/api/payments-by-property
```

**Exemplo de Resposta:**
```json
{
  "success": true,
  "data": [
    {"property_id": 1, "total_payments": 15750.50},
    {"property_id": 2, "total_payments": 22300.75},
    {"property_id": 3, "total_payments": 18900.25}
  ],
  "total_properties": 8
}
```

#### Endpoint B: Vendas por Mês
```bash
curl http://localhost:8000/api/sales-by-month
```

**Exemplo de Resposta:**
```json
{
  "success": true,
  "data": [
    {"month_year": "08/2023", "total_sales": 45200.30},
    {"month_year": "09/2023", "total_sales": 38750.80},
    {"month_year": "10/2023", "total_sales": 52100.45}
  ],
  "total_months": 6
}
```

#### Endpoint C: Percentual por Tipo
```bash
curl http://localhost:8000/api/percentage-by-type
```

**Exemplo de Resposta:**
```json
{
  "success": true,
  "data": [
    {"property_type": "Apartamento", "sales_count": 15, "percentage": 45.45},
    {"property_type": "Casa", "sales_count": 12, "percentage": 36.36},
    {"property_type": "Terreno", "sales_count": 6, "percentage": 18.18}
  ],
  "total_types": 5
}
```

### 3. Documentação Interativa

Acesse `http://localhost:8000/docs` para ver a documentação interativa do Swagger UI, onde você pode testar todos os endpoints diretamente no navegador.

### 4. Verificação de Saúde

```bash
curl http://localhost:8000/health
```

Este endpoint verifica se a API está funcionando e se a conexão com o banco está ativa.
