#!/usr/bin/env python3
"""
Script de seed para popular o banco de dados com dados de exemplo.
Insere 10 smartphones no banco de dados para testes caso não existam produtos.
"""

from database import Database


SAMPLE_PRODUCTS = [
    ("iPhone 15 Pro", 7999.00, 15),
    ("Samsung Galaxy S24", 5999.00, 20),
    ("Google Pixel 8", 4499.00, 12),
    ("OnePlus 12", 3999.00, 18),
    ("Xiaomi 14", 3499.00, 25),
    ("Motorola Edge 50", 3299.00, 16),
    ("Nothing Phone 2", 2999.00, 10),
    ("Realme 12 Pro", 2499.00, 22),
    ("POCO X6 Pro", 2199.00, 30),
    ("Samsung Galaxy A55", 2099.00, 28),
]


def seed_products():
    """Insere produtos smartphone no banco de dados"""
    db = Database()
    
    inserted_count = 0
    
    for name, price, stock in SAMPLE_PRODUCTS:
        try:
            product_id = db.create_product(name, price, stock)
            print(f"✓ {name} (ID: {product_id}) - R$ {price:.2f} - {stock} unidades")
            inserted_count += 1
        except Exception as e:
            print(f"✗ Erro ao inserir {name}: {e}")
    
    print(f"\n{inserted_count} produtos inseridos com sucesso!")


def seed_if_empty():
    """Insere produtos apenas se o banco estiver vazio"""
    db = Database()
    product_count = db.count_products()
    
    if product_count == 0:
        print("Populando banco de dados com dados de exemplo...\n")
        seed_products()
    else:
        print(f"Banco de dados já contém {product_count} produtos. Pulando seed.")


if __name__ == "__main__":
    seed_products()
