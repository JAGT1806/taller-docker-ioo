import psycopg2
import os

from sympy import Product


class Database:

    def __init__(self):
        self.conn = psycopg2.connect(
            host = os.environ.get("DB_HOST", "db"),
            database = os.environ.get("DB_NAME", "tallerpoo"),
            user = os.environ.get("DB_USER", "admin"),
            password = os.environ.get("DB_PASS", "admin123")
        )
        self.conn.autocommit = True

    def cursor(self):
        return self.conn.cursor()

    def close(self):
        return self.conn.close()

class Product:

    def __init__(self, name: str, price: float, amount: int, id: int = None):
        self.id = id
        self.name = name
        self.price = price
        self.amount = amount

    @staticmethod
    def findAll() -> list:
        db = Database()
        cur = db.cursor()
        cur.execute("SELECT id, name, price, amount FROM products ORDER BY id;")
        rows = cur.fetchall()
        db.close()
        return [Product(r[1], r[2], r[3], r[0]) for r in rows]

    @staticmethod
    def findById(id: int) -> Product:
        db = Database()
        cur = db.cursor()
        cur.execute("SELECT id, name, price, amount FROM products WHERE id = %s;", [id])
        r = cur.fetchone()
        db.close()
        return Product(r[1], r[2], r[3], r[0]) if r else None

    @staticmethod
    def save(self):
        db = Database()
        cur = db.cursor()

        if self.id is None:
            cur.execute("INSERT INTO products (name, price, amount) VALUES (%s, %s, %s);", [self.name, self.price, self.amount])
        else:
            cur.execute("UPDATE products SET name = %s, price = %s, amount = %s WHERE id = %s;", [self.name, self.price, self.amount, self.id])

    @staticmethod
    def deleteById(id: int):
        db = Database()
        cur = db.cursor()
        cur.execute("DELETE FROM products WHERE id = %s;", [id])
        db.close()