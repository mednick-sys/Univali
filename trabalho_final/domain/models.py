from pydantic import BaseModel
from decimal import Decimal
from typing import Optional
from datetime import date

class PropertyType(BaseModel):
    """
    Representa um tipo de imóvel (ex: apartamento, casa, galpão)
    """
    id: int
    name: str
    description: Optional[str]

class Property(BaseModel):
    """
    Representa um imóvel cadastrado.
    Relacionado a um tipo de imóvel.
    """
    id: int
    code: str
    title: str
    description: Optional[str]
    property_type_id: int
    address: Optional[str]

class Payment(BaseModel):
    """
    Representa um pagamento realizado para um imóvel específico
    """
    id: int
    payment_date: date
    amount: Decimal
    property_id: int
    notes: Optional[str]

class PaymentRecord(BaseModel):
    """
    Estrutura agregada de pagamento que será retornada na consulta
    Contém dados do pagamento, imóvel e tipo do imóvel
    """
    id_venda: int
    data_do_pagamento: date
    valor_do_pagamento: Decimal
    codigo_imovel: str
    descricao_imovel: str
    tipo_imovel: str
