import sqlite3


class Database:
    def __init__(self, db_name="sales.db"):
        self.db_name = db_name
        self.create_tables()

    def get_connection(self):
        """Cria uma conexão com o banco de dados"""
        return sqlite3.connect(self.db_name)

    def create_tables(self):
        """Cria as tabelas necessárias no banco de dados"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                stock INTEGER NOT NULL DEFAULT 0
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                total REAL NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS sale_items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sale_id INTEGER NOT NULL,
                product_id INTEGER NOT NULL,
                quantity INTEGER NOT NULL,
                unit_price REAL NOT NULL,
                subtotal REAL NOT NULL,
                FOREIGN KEY (sale_id) REFERENCES sales(id),
                FOREIGN KEY (product_id) REFERENCES products(id)
            )
        ''')
        
        conn.commit()
        conn.close()

    def create_product(self, name, price, stock):
        """Cadastra um novo produto no banco de dados"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO products (name, price, stock) VALUES (?, ?, ?)",
            (name, price, stock)
        )
        product_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return product_id

    def list_products(self):
        """Lista todos os produtos cadastrados"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, price, stock FROM products ORDER BY name")
        products = cursor.fetchall()
        conn.close()
        return products

    def get_product(self, product_id):
        """Busca um produto pelo ID"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, price, stock FROM products WHERE id = ?", (product_id,))
        product = cursor.fetchone()
        conn.close()
        return product

    def update_stock(self, product_id, quantity):
        """Atualiza o estoque de um produto"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            "UPDATE products SET stock = stock + ? WHERE id = ?",
            (quantity, product_id)
        )
        conn.commit()
        conn.close()

    def count_products(self):
        """Retorna o número de produtos cadastrados"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM products")
        count = cursor.fetchone()[0]
        conn.close()
        return count

    def create_sale(self, items):
        """
        Cria uma nova venda com os itens especificados
        items: lista de tuplas (product_id, quantity)
        Retorna o ID da venda ou None se houver erro
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        try:
            # Verificar estoque e calcular total
            total = 0
            sale_items = []
            
            for product_id, quantity in items:
                cursor.execute("SELECT name, price, stock FROM products WHERE id = ?", (product_id,))
                product = cursor.fetchone()
                
                if not product:
                    print(f"Erro: Produto ID {product_id} não encontrado")
                    return None
                
                name, price, stock = product
                
                if stock < quantity:
                    print(f"Erro: Estoque insuficiente para {name}. Disponível: {stock}")
                    return None
                
                subtotal = price * quantity
                total += subtotal
                sale_items.append((product_id, quantity, price, subtotal))
            
            # Criar a venda
            cursor.execute("INSERT INTO sales (total) VALUES (?)", (total,))
            sale_id = cursor.lastrowid
            
            # Adicionar itens da venda e atualizar estoque
            for product_id, quantity, price, subtotal in sale_items:
                cursor.execute(
                    "INSERT INTO sale_items (sale_id, product_id, quantity, unit_price, subtotal) VALUES (?, ?, ?, ?, ?)",
                    (sale_id, product_id, quantity, price, subtotal)
                )
                cursor.execute(
                    "UPDATE products SET stock = stock - ? WHERE id = ?",
                    (quantity, product_id)
                )
            
            conn.commit()
            return sale_id
            
        except Exception as e:
            conn.rollback()
            print(f"Erro ao criar venda: {e}")
            return None
        finally:
            conn.close()

    def get_sale(self, sale_id):
        """Busca uma venda pelo ID com todos os seus itens"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Buscar dados da venda
        cursor.execute("SELECT id, created_at, total FROM sales WHERE id = ?", (sale_id,))
        sale = cursor.fetchone()
        
        if not sale:
            conn.close()
            return None
        
        # Buscar itens da venda
        cursor.execute('''
            SELECT p.name, si.quantity, si.unit_price, si.subtotal
            FROM sale_items si
            JOIN products p ON si.product_id = p.id
            WHERE si.sale_id = ?
        ''', (sale_id,))
        items = cursor.fetchall()
        
        conn.close()
        
        return {
            'id': sale[0],
            'created_at': sale[1],
            'total': sale[2],
            'items': items
        }

    def list_sales(self):
        """Lista todas as vendas"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, created_at, total FROM sales ORDER BY created_at DESC")
        sales = cursor.fetchall()
        conn.close()
        return sales
