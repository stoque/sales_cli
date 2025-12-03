# Sistema de Controle de Vendas - CLI

Sistema simples de controle de vendas via linha de comando desenvolvido em Python com SQLite.

## Descrição

Protótipo de Sistema de Controle de Vendas implementado inteiramente em Python, permitindo cadastrar produtos, selecionar itens para venda, calcular o valor total do pedido e exibir um resumo final da compra. O sistema simula o funcionamento básico de uma loja com controle automático de estoque.

## Funcionalidades

- **Cadastrar Produtos**: Adicione produtos com nome, preço e quantidade em estoque
- **Listar Produtos**: Visualize todos os produtos cadastrados com informações completas
- **Realizar Vendas**: Selecione múltiplos produtos e quantidades para criar uma venda
- **Controle de Estoque**: Atualização automática do estoque após cada venda
- **Consultar Venda**: Veja os detalhes completos de uma venda específica
- **Histórico de Vendas**: Visualize todas as vendas realizadas com data/hora e valor total

## Tecnologias

- **Python 3.6+**
- **SQLite3**

## Requisitos

- Python 3.6 ou superior

## Como Executar

1. **Clone ou baixe o projeto**

2. **Execute o sistema**:
```bash
python sales_cli/main.py
```

O banco de dados `sales.db` será criado automaticamente na primeira execução.

## Banco de Dados

O sistema utiliza SQLite com três tabelas principais:

### Tabela: `products`
- `id`: Identificador único (autoincrement)
- `name`: Nome do produto
- `price`: Preço unitário
- `stock`: Quantidade disponível

### Tabela: `sales`
- `id`: Identificador único (autoincrement)
- `created_at`: Data e hora da venda (timestamp automático)
- `total`: Valor total da venda

### Tabela: `sale_items`
- `id`: Identificador único (autoincrement)
- `sale_id`: Referência à venda (chave estrangeira)
- `product_id`: Referência ao produto (chave estrangeira)
- `quantity`: Quantidade vendida
- `unit_price`: Preço do produto no momento da venda
- `subtotal`: Valor total do item (quantidade × preço)