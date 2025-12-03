"""
Módulo de Serviços de Negócio
Funções que implementam a lógica de produtos e vendas
"""

from ui import (
    get_product_input,
    display_products,
    display_available_products,
    get_product_id_from_user,
    get_quantity_from_user,
    display_sale_summary,
    confirm_sale,
    get_sale_id_input,
    display_sale_detail,
    display_sales_list,
)


def register_product(db):
    """Cadastra um novo produto"""
    try:
        name, price, stock = get_product_input()
        product_id = db.create_product(name, price, stock)
        print(f"\n✓ Produto cadastrado com sucesso! ID: {product_id}")
    except ValueError as e:
        print(f"Erro: {e}")


def list_products(db):
    """Lista todos os produtos cadastrados"""
    print("\n--- PRODUTOS CADASTRADOS ---")
    products = db.list_products()
    display_products(products)


def add_item_to_cart(db, items):
    """Adiciona um item ao carrinho de vendas"""
    product_id = get_product_id_from_user()
    
    if product_id is None:
        return False
    
    if product_id == 0:
        return True  # Sinaliza finalização
    
    product = db.get_product(product_id)
    if not product:
        print("Produto não encontrado!")
        return False
    
    quantity = get_quantity_from_user()
    if quantity is None:
        return False
    
    items.append((product_id, quantity))
    print(f"✓ {quantity}x {product[1]} adicionado")
    return False


def collect_sale_items(db):
    """Coleta os itens da venda do usuário"""
    items = []
    print("\nAdicione produtos à venda (digite 0 no ID para finalizar):")
    
    while True:
        should_finish = add_item_to_cart(db, items)
        if should_finish:
            break
    
    return items


def calculate_sale_summary(db, items):
    """Calcula e retorna o resumo da venda"""
    summary = []
    total = 0
    
    for product_id, quantity in items:
        product = db.get_product(product_id)
        _, name, price, _ = product
        subtotal = price * quantity
        total += subtotal
        summary.append({
            'quantity': quantity,
            'name': name,
            'price': price,
            'subtotal': subtotal
        })
    
    return summary, total


def process_sale(db, items):
    """Processa a venda confirmada"""
    sale_id = db.create_sale(items)
    
    if sale_id:
        print(f"\n✓ Venda realizada com sucesso! ID: {sale_id}")
    else:
        print("\n✗ Erro ao realizar venda.")


def make_sale(db):
    """Realiza uma nova venda"""
    print("\n--- REALIZAR VENDA ---")
    
    products = db.list_products()
    if not products:
        print("Nenhum produto cadastrado. Cadastre produtos primeiro.")
        return
    
    display_available_products(products)
    
    items = collect_sale_items(db)
    if not items:
        print("Nenhum item adicionado. Venda cancelada.")
        return
    
    summary, total = calculate_sale_summary(db, items)
    display_sale_summary(summary, total)
    
    if confirm_sale():
        process_sale(db, items)
    else:
        print("Venda cancelada.")


def view_sale(db):
    """Consulta uma venda específica"""
    print("\n--- CONSULTAR VENDA ---")
    
    try:
        sale_id = get_sale_id_input()
        sale = db.get_sale(sale_id)
        
        if not sale:
            print("Venda não encontrada!")
            return
        
        display_sale_detail(sale)
        
    except ValueError:
        print("ID inválido!")


def list_sales(db):
    """Lista todas as vendas"""
    print("\n--- HISTÓRICO DE VENDAS ---")
    sales = db.list_sales()
    display_sales_list(sales)
