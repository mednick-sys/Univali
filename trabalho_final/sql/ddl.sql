-- Parte 1: Criar as tabelas necessárias

-- Cria o schema para organizar as tabelas
CREATE SCHEMA IF NOT EXISTS real_estate;

-- Tabela para os tipos de imóveis (Apartamento, Casa, etc.)
CREATE TABLE IF NOT EXISTS real_estate.property_type (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    description TEXT
);

-- Tabela para os imóveis
CREATE TABLE IF NOT EXISTS real_estate.property (
    id SERIAL PRIMARY KEY,
    code VARCHAR(20) NOT NULL UNIQUE,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    address TEXT,
    property_type_id INT NOT NULL,
    CONSTRAINT fk_property_type
        FOREIGN KEY(property_type_id)
        REFERENCES real_estate.property_type(id)
        ON DELETE CASCADE
);

-- Tabela para os pagamentos
CREATE TABLE IF NOT EXISTS real_estate.payment (
    id SERIAL PRIMARY KEY,
    payment_date DATE NOT NULL,
    amount DECIMAL(12, 2) NOT NULL,
    notes TEXT,
    property_id INT NOT NULL,
    CONSTRAINT fk_property
        FOREIGN KEY(property_id)
        REFERENCES real_estate.property(id)
        ON DELETE CASCADE
);

-- Parte 1d: Consulta SQL para retornar a estrutura análoga ao enunciado
-- Esta query é executada na função fetch_payment_records() em domain/repositories.py
/*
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
ORDER BY p.payment_date, p.id;
*/

