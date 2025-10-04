from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from modules.analytics import PaymentAnalytics
from config.sql_connection import DatabaseConnection
import uvicorn
import asyncio

# Criar instância do FastAPI
app = FastAPI(
    title="Real Estate Payment Analytics API",
    description="API REST para análise de dados de pagamentos imobiliários - Parte 2 do Trabalho",
    version="1.0.0"
)

# Configurar CORS para permitir requisições de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
async def startup_event():
    """
    Inicializa o pool de conexões do banco ao iniciar a API
    """
    await DatabaseConnection.init_pool()

@app.on_event("shutdown")
async def shutdown_event():
    """
    Fecha o pool de conexões ao encerrar a API
    """
    await DatabaseConnection.close_pool()

@app.get("/")
async def root():
    """
    Endpoint raiz com informações da API
    """
    return {
        "message": "Real Estate Payment Analytics API",
        "version": "1.0.0",
        "endpoints": {
            "payments_by_property": "/api/payments-by-property",
            "sales_by_month": "/api/sales-by-month", 
            "percentage_by_type": "/api/percentage-by-type"
        }
    }

@app.get("/api/payments-by-property")
async def get_payments_by_property():
    """
    Endpoint 'a': Retorna lista com id de cada imóvel e soma de pagamentos
    Exemplo: [{"property_id": 18, "total_payments": 7000}, ...]
    """
    try:
        result = await PaymentAnalytics.get_payments_by_property()
        return {
            "success": True,
            "data": result,
            "total_properties": len(result)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar pagamentos por imóvel: {str(e)}")

@app.get("/api/sales-by-month")
async def get_sales_by_month():
    """
    Endpoint 'b': Retorna lista com mês/ano e total de vendas
    Exemplo: [{"month_year": "11/2022", "total_sales": 23000}, ...]
    """
    try:
        result = await PaymentAnalytics.get_sales_by_month()
        return {
            "success": True,
            "data": result,
            "total_months": len(result)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar vendas por mês: {str(e)}")

@app.get("/api/percentage-by-type")
async def get_percentage_by_property_type():
    """
    Endpoint 'c': Retorna lista com tipo de imóvel e percentual de vendas
    Exemplo: [{"property_type": "Apartamento", "percentage": 50.0}, ...]
    """
    try:
        result = await PaymentAnalytics.get_percentage_by_property_type()
        return {
            "success": True,
            "data": result,
            "total_types": len(result)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro ao buscar percentual por tipo: {str(e)}")

@app.get("/health")
async def health_check():
    """
    Endpoint de verificação de saúde da API
    """
    try:
        # Testa conexão com banco
        pool = await DatabaseConnection.get_connection()
        async with pool as conn:
            await conn.fetchval("SELECT 1")
        
        return {
            "status": "healthy",
            "database": "connected",
            "message": "API funcionando corretamente"
        }
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Erro de conectividade: {str(e)}")

def run_server():
    """
    Função para executar o servidor
    """
    print("🚀 Iniciando servidor FastAPI...")
    print("📊 Endpoints disponíveis:")
    print("   GET /api/payments-by-property - Pagamentos por imóvel")
    print("   GET /api/sales-by-month - Vendas por mês")
    print("   GET /api/percentage-by-type - Percentual por tipo")
    print("   GET /health - Verificação de saúde")
    print("\n🌐 Acesse: http://localhost:8000/docs para documentação interativa")
    
    uvicorn.run(
        "api_server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    run_server()
