#!/usr/bin/env python3
"""
Sistema de Controle de Vendas - CLI
Sistema simples para gerenciar produtos e vendas via linha de comando
"""

from database import Database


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


def register_product(db):
    """Cadastra um novo produto"""
    print("\n--- CADASTRAR PRODUTO ---")
    
    try:
        name = input("Nome do produto: ").strip()
        if not name:
            print("Erro: Nome não pode ser vazio!")
            return
        
        price = float(input("Preço: R$ "))
        if price <= 0:
            print("Erro: Preço deve ser maior que zero!")
            return
        
        stock = int(input("Quantidade em estoque: "))
        if stock < 0:
            print("Erro: Estoque não pode ser negativo!")
            return
        
        product_id = db.create_product(name, price, stock)
        print(f"\n✓ Produto cadastrado com sucesso! ID: {product_id}")
        
    except ValueError:
        print("Erro: Valor inválido!")


def list_products(db):
    """Lista todos os produtos cadastrados"""
    print("\n--- PRODUTOS CADASTRADOS ---")
    
    products = db.list_products()
    
    if not products:
        print("Nenhum produto cadastrado.")
        return
    
    print(f"\n{'ID':<5} {'Nome':<30} {'Preço':<12} {'Estoque':<10}")
    print("-" * 60)
    
    for product in products:
        product_id, name, price, stock = product
        print(f"{product_id:<5} {name:<30} R$ {price:>8.2f} {stock:>8}")


def make_sale(db):
    """Realiza uma nova venda"""
    print("\n--- REALIZAR VENDA ---")
    
    # Mostrar produtos disponíveis
    products = db.list_products()
    
    if not products:
        print("Nenhum produto cadastrado. Cadastre produtos primeiro.")
        return
    
    print("\nProdutos disponíveis:")
    print(f"{'ID':<5} {'Nome':<30} {'Preço':<12} {'Estoque':<10}")
    print("-" * 60)
    
    for product in products:
        product_id, name, price, stock = product
        print(f"{product_id:<5} {name:<30} R$ {price:>8.2f} {stock:>8}")
    
    # Coletar itens da venda
    items = []
    print("\nAdicione produtos à venda (digite 0 no ID para finalizar):")
    
    while True:
        try:
            product_id = int(input("\nID do produto: "))
            
            if product_id == 0:
                break
            
            # Verificar se produto existe
            product = db.get_product(product_id)
            if not product:
                print("Produto não encontrado!")
                continue
            
            quantity = int(input("Quantidade: "))
            if quantity <= 0:
                print("Quantidade deve ser maior que zero!")
                continue
            
            items.append((product_id, quantity))
            print(f"✓ {quantity}x {product[1]} adicionado")
            
        except ValueError:
            print("Valor inválido!")
    
    if not items:
        print("Nenhum item adicionado. Venda cancelada.")
        return
    
    # Confirmar venda
    print("\n--- RESUMO DA VENDA ---")
    temp_total = 0
    for product_id, quantity in items:
        product = db.get_product(product_id)
        subtotal = product[2] * quantity
        temp_total += subtotal
        print(f"{quantity}x {product[1]:<30} R$ {product[2]:>8.2f} = R$ {subtotal:>8.2f}")
    
    print("-" * 60)
    print(f"{'TOTAL':<40} R$ {temp_total:>8.2f}")
    
    confirm = input("\nConfirmar venda? (s/n): ").lower()
    
    if confirm == 's':
        sale_id = db.create_sale(items)
        if sale_id:
            print(f"\n✓ Venda realizada com sucesso! ID: {sale_id}")
        else:
            print("\n✗ Erro ao realizar venda.")
    else:
        print("Venda cancelada.")


def view_sale(db):
    """Consulta uma venda específica"""
    print("\n--- CONSULTAR VENDA ---")
    
    try:
        sale_id = int(input("ID da venda: "))
        sale = db.get_sale(sale_id)
        
        if not sale:
            print("Venda não encontrada!")
            return
        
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
        
    except ValueError:
        print("ID inválido!")


def list_sales(db):
    """Lista todas as vendas"""
    print("\n--- HISTÓRICO DE VENDAS ---")
    
    sales = db.list_sales()
    
    if not sales:
        print("Nenhuma venda registrada.")
        return
    
    print(f"\n{'ID':<8} {'Data/Hora':<25} {'Total':<15}")
    print("-" * 50)
    
    for sale in sales:
        sale_id, datetime, total = sale
        print(f"{sale_id:<8} {datetime:<25} R$ {total:>10.2f}")


def main():
    db = Database()
    
    while True:
        show_main_menu()
        
        try:
            option = input("\nEscolha uma opção: ").strip()
            
            if option == '1':
                register_product(db)
            elif option == '2':
                list_products(db)
            elif option == '3':
                make_sale(db)
            elif option == '4':
                view_sale(db)
            elif option == '5':
                list_sales(db)
            elif option == '6':
                print("\nEncerrando sistema...")
                break
            else:
                print("\nOpção inválida!")
            
            input("\nPressione ENTER para continuar...")
            clear_screen()
            
        except KeyboardInterrupt:
            print("\n\nEncerrando sistema...")
            break


if __name__ == "__main__":
    main()
