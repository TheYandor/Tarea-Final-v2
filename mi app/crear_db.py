import sqlite3
import hashlib

def hash_password(password):
    """Hashea la contraseña usando SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

conn = sqlite3.connect('database.db')
c = conn.cursor()

# Eliminar tabla si existe y crear nueva
c.execute('DROP TABLE IF EXISTS users')
c.execute ('''
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT NOT NULL UNIQUE,
        password TEXT NOT NULL
    )
''')

# Usuario administrador con contraseña hasheada (user: admin password:1234)
admin_password_hash = hash_password('1234')
c.execute("INSERT INTO users (username, password) VALUES (?, ?)", ('admin', admin_password_hash))

# Guardar los cambios y cerrar la conexión
conn.commit()
conn.close()
