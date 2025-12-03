#!/usr/bin/env python3
"""
Sistema de Controle de Vendas - CLI
Sistema simples para gerenciar produtos e vendas via linha de comando
"""

from database import Database
from ui import clear_screen, show_main_menu
from services import (
    register_product,
    list_products,
    make_sale,
    view_sale,
    list_sales,
)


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
