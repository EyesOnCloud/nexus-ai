import os
import sqlite3
from pathlib import Path
from contextlib import contextmanager

TABLES = {
    'customers': ('name', 'email', 'verified'),
    'products': ('name', 'price_cents'),
    'orders': ('customer_id', 'product_id', 'amount_cents', 'status'),
    'shipments': ('order_id', 'tracking', 'status'),
    'tickets': ('customer_id', 'subject', 'status'),
    'invoices': ('order_id', 'amount_cents', 'status'),
    'refunds': ('order_id', 'amount_cents', 'status'),
    'policies': ('title', 'body'),
    'incidents': ('title', 'status'),
    'employees': ('name', 'department'),
    'suppliers': ('name', 'status'),
    'audit': ('action', 'detail'),
}
SCHEMA = '''
CREATE TABLE IF NOT EXISTS customers(id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, verified INTEGER);
CREATE TABLE IF NOT EXISTS products(id INTEGER PRIMARY KEY, name TEXT, price_cents INTEGER);
CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id), product_id INTEGER REFERENCES products(id), amount_cents INTEGER, status TEXT);
CREATE TABLE IF NOT EXISTS shipments(id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders(id), tracking TEXT, status TEXT);
CREATE TABLE IF NOT EXISTS tickets(id INTEGER PRIMARY KEY, customer_id INTEGER REFERENCES customers(id), subject TEXT, status TEXT);
CREATE TABLE IF NOT EXISTS invoices(id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders(id), amount_cents INTEGER, status TEXT);
CREATE TABLE IF NOT EXISTS refunds(id INTEGER PRIMARY KEY, order_id INTEGER REFERENCES orders(id), amount_cents INTEGER, status TEXT);
CREATE TABLE IF NOT EXISTS policies(id INTEGER PRIMARY KEY, title TEXT, body TEXT);
CREATE TABLE IF NOT EXISTS incidents(id INTEGER PRIMARY KEY, title TEXT, status TEXT);
CREATE TABLE IF NOT EXISTS employees(id INTEGER PRIMARY KEY, name TEXT, department TEXT);
CREATE TABLE IF NOT EXISTS suppliers(id INTEGER PRIMARY KEY, name TEXT, status TEXT);
CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, action TEXT, detail TEXT);
'''
@contextmanager
def db():
    path = Path(os.getenv('NEXUS_DB', 'data/nexus.db'))
    path.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(path)
    con.row_factory = sqlite3.Row
    con.execute('PRAGMA foreign_keys=ON')
    try:
        with con:
            yield con
    finally:
        con.close()

def initialize():
    with db() as c:
        c.executescript(SCHEMA)
        if c.execute('SELECT count(*) FROM customers').fetchone()[0]:
            return
        seed = {
            'customers': [('Asha Rao','asha@example.test',1),('Asha Rao','asha2@example.test',0),('Ravi Shah','ravi@example.test',1)],
            'products': [('Laptop',89900),('Headset',7900)],
            'orders': [(1,1,89900,'delivered'),(1,2,7900,'delivered'),(3,2,7900,'shipped')],
            'shipments': [(1,'TRK-101','delivered'),(2,'TRK-102','delivered'),(3,'TRK-103','delayed')],
            'tickets': [(1,'Damaged laptop','open'),(3,'Delayed shipment','open')],
            'invoices': [(1,89900,'paid'),(2,7900,'paid'),(3,7900,'paid')],
            'refunds': [],
            'policies': [('Refund policy','Verified order owners may request refunds for eligible delivered goods. All refunds require human approval; amounts above $100 require a manager.'),('Leave policy','Employees receive 18 annual leave days.'),('Shipping policy','Delayed shipments should be investigated before promising delivery dates.')],
            'incidents': [('Shipment API timeout','open')],
            'employees': [('Demo Employee','Support')],
            'suppliers': [('Demo Logistics','active')],
        }
        for table, rows in seed.items():
            cols = TABLES[table]
            c.executemany(f'INSERT INTO {table} ({",".join(cols)}) VALUES ({",".join("?" for _ in cols)})', rows)

def records(table):
    if table not in TABLES: raise ValueError('Unknown module')
    with db() as c: return [dict(r) for r in c.execute(f'SELECT * FROM {table} ORDER BY id')]
