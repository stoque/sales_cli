"""
Módulo de Interface do Usuário
Funções para menus, inputs e exibição de informações
"""


def clear_screen():
    """Limpa a tela do terminal"""
    print("\n" * 2)


def show_main_menu():
    """Exibe o menu principal do sistema"""
    print("=" * 50)
    print("  SISTEMA DE CONTROLE DE VENDAS")
    print("=" * 50)
    print("\n1. Cadastrar Produto")
    print("2. Listar Produtos")
    print("3. Realizar Venda")
    print("4. Consultar Venda")
    print("5. Listar Vendas")
    print("6. Sair")
    print("\n" + "=" * 50)


def get_product_input():
    """Coleta dados de um novo produto do usuário"""
    print("\n--- CADASTRAR PRODUTO ---")
    
    name = input("Nome do produto: ").strip()
    if not name:
        raise ValueError("Nome não pode ser vazio!")
    
    price = float(input("Preço: R$ "))
    if price <= 0:
        raise ValueError("Preço deve ser maior que zero!")
    
    stock = int(input("Quantidade em estoque: "))
    if stock < 0:
        raise ValueError("Estoque não pode ser negativo!")
    
    return name, price, stock


def display_products(products):
    """Exibe lista de produtos formatada"""
    if not products:
        print("Nenhum produto cadastrado.")
        return
    
    print(f"\n{'ID':<5} {'Nome':<30} {'Preço':<12} {'Estoque':<10}")
    print("-" * 60)
    
    for product_id, name, price, stock in products:
        print(f"{product_id:<5} {name:<30} R$ {price:>8.2f} {stock:>8}")


def display_available_products(products):
    """Exibe a lista de produtos disponíveis"""
    print("\nProdutos disponíveis:")
    display_products(products)


def get_product_id_from_user():
    """Solicita o ID do produto ao usuário"""
    try:
        return int(input("\nID do produto: "))
    except ValueError:
        print("Valor inválido!")
        return None


def get_quantity_from_user():
    """Solicita a quantidade ao usuário"""
    try:
        quantity = int(input("Quantidade: "))
        if quantity <= 0:
            print("Quantidade deve ser maior que zero!")
            return None
        return quantity
    except ValueError:
        print("Valor inválido!")
        return None


def display_sale_summary(summary, total):
    """Exibe o resumo da venda"""
    print("\n--- RESUMO DA VENDA ---")
    
    for item in summary:
        print(f"{item['quantity']}x {item['name']:<30} "
              f"R$ {item['price']:>8.2f} = R$ {item['subtotal']:>8.2f}")
    
    print("-" * 60)
    print(f"{'TOTAL':<40} R$ {total:>8.2f}")


def confirm_sale():
    """Solicita confirmação da venda ao usuário"""
    response = input("\nConfirmar venda? (s/n): ").lower()
    return response == 's'


def get_sale_id_input():
    """Solicita o ID da venda ao usuário"""
    return int(input("ID da venda: "))


def display_sale_detail(sale):
    """Exibe os detalhes de uma venda"""
    print(f"\nVenda ID: {sale['id']}")
    print(f"Data/Hora: {sale['created_at']}")
    print("\nItens:")
    print(f"{'Produto':<30} {'Qtd':<8} {'Preço Unit.':<12} {'Subtotal':<12}")
    print("-" * 65)
    
    for item in sale['items']:
        name, quantity, unit_price, subtotal = item
        print(f"{name:<30} {quantity:<8} R$ {unit_price:>8.2f} R$ {subtotal:>8.2f}")
    
    print("-" * 65)
    print(f"{'TOTAL':<50} R$ {sale['total']:>8.2f}")


def display_sales_list(sales):
    """Exibe lista de vendas"""
    if not sales:
        print("Nenhuma venda registrada.")
        return
    
    print(f"\n{'ID':<8} {'Data/Hora':<25} {'Total':<15}")
    print("-" * 50)
    
    for sale_id, datetime, total in sales:
        print(f"{sale_id:<8} {datetime:<25} R$ {total:>10.2f}")
