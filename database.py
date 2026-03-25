import sqlite3
from datetime import datetime

DATABASE = 'veterinaria.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contactos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            email TEXT NOT NULL,
            telefono TEXT,
            mensaje TEXT NOT NULL,
            fecha_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def save_contacto(nombre, email, telefono, mensaje):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO contactos (nombre, email, telefono, mensaje)
        VALUES (?, ?, ?, ?)
    ''', (nombre, email, telefono, mensaje))
    conn.commit()
    conn.close()
    return True

def get_contactos():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM contactos ORDER BY fecha_envio DESC')
    contactos = cursor.fetchall()
    conn.close()
    return contactos
