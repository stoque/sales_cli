# Sistema de Controle de Vendas - CLI

Sistema simples de controle de vendas via linha de comando desenvolvido em Python com SQLite.

## 📋 Descrição

Protótipo de Sistema de Controle de Vendas implementado inteiramente em Python, permitindo cadastrar produtos, selecionar itens para venda, calcular o valor total do pedido e exibir um resumo final da compra. O sistema simula o funcionamento básico de uma loja com controle automático de estoque.

## ✨ Funcionalidades

- ✅ **Cadastrar Produtos**: Adicione produtos com nome, preço e quantidade em estoque
- ✅ **Listar Produtos**: Visualize todos os produtos cadastrados com informações completas
- ✅ **Realizar Vendas**: Selecione múltiplos produtos e quantidades para criar uma venda
- ✅ **Controle de Estoque**: Atualização automática do estoque após cada venda
- ✅ **Consultar Venda**: Veja os detalhes completos de uma venda específica
- ✅ **Histórico de Vendas**: Visualize todas as vendas realizadas com data/hora e valor total

## 🛠️ Tecnologias

- **Python 3.6+**
- **SQLite3**

## 📁 Estrutura do Projeto

```
sales_cli/
├── README.md
├── sales_cli/
│   ├── main.py       # Entry point da aplicação
│   ├── database.py   # Camada de banco de dados
│   ├── services.py   # Lógica de negócio (produtos e vendas)
│   └── ui.py         # Interface do usuário (menus, inputs, displays)
└── sales.db          # Banco de dados SQLite (gerado automaticamente)
```

## 🚀 Como Executar

1. **Clone ou baixe o projeto**

2. **Execute o sistema**:
```bash
python sales_cli/main.py
```

O banco de dados `sales.db` será criado automaticamente na primeira execução.

## 📖 Como Usar

### Menu Principal

Ao executar o sistema, você verá o menu com as seguintes opções:

```
==================================================
  SISTEMA DE CONTROLE DE VENDAS
==================================================

1. Cadastrar Produto
2. Listar Produtos
3. Realizar Venda
4. Consultar Venda
5. Listar Vendas
6. Sair

==================================================
```

### 1️⃣ Cadastrar Produto

Permite adicionar um novo produto ao sistema:
- **Nome**: Nome do produto
- **Preço**: Valor unitário em reais
- **Estoque**: Quantidade disponível

### 2️⃣ Listar Produtos

Exibe todos os produtos cadastrados em formato de tabela com ID, nome, preço e estoque.

### 3️⃣ Realizar Venda

Processo de venda:
1. Sistema exibe todos os produtos disponíveis
2. Digite o ID do produto desejado
3. Informe a quantidade
4. Repita para adicionar mais produtos (digite 0 para finalizar)
5. Revise o resumo da venda
6. Confirme ou cancele a operação

O sistema valida automaticamente:
- Disponibilidade do produto
- Estoque suficiente
- Atualiza o estoque após confirmação

### 4️⃣ Consultar Venda

Permite visualizar detalhes de uma venda específica informando seu ID:
- Data e hora da venda
- Lista de produtos vendidos
- Quantidades e valores
- Total da venda

### 5️⃣ Listar Vendas

Exibe o histórico completo de vendas com ID, data/hora e valor total, ordenado da mais recente para a mais antiga.

## 💾 Banco de Dados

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

## 📝 Requisitos

- Python 3.6 ou superior (nenhuma biblioteca externa necessária)

## 👨‍💻 Desenvolvimento

O projeto foi desenvolvido com foco em:
- Simplicidade e clareza de código
- Boas práticas de programação
- Estrutura modular com separação de responsabilidades:
  - **ui.py**: Responsável por toda a interação com o usuário
  - **services.py**: Implementa a lógica de negócio
  - **database.py**: Gerencia a camada de dados
  - **main.py**: Orquestra o fluxo da aplicação
- Experiência do usuário via CLI