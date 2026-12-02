import sqlite3
import os
from werkzeug.security import generate_password_hash

ruta_db = os.path.join(os.path.dirname(__file__), 'portafolio.db')
conexion = sqlite3.connect(ruta_db)
cursor   = conexion.cursor()

# --- Tabla de Usuarios ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS Usuarios (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre   TEXT NOT NULL,
    correo   TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    rol      TEXT NOT NULL
)
''')

# --- Tabla de Documentos ---
cursor.execute('''
CREATE TABLE IF NOT EXISTS Documentos (
    id               INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario_id       INTEGER NOT NULL,
    nombre_actividad TEXT,
    tipo_formacion   TEXT,
    institucion      TEXT,
    fecha_emision    TEXT,
    horas            INTEGER,
    estado           TEXT DEFAULT 'Pendiente',
    url_archivo      TEXT,
    fecha_registro   DATETIME,
    comentario_admin TEXT,
    FOREIGN KEY(usuario_id) REFERENCES Usuarios(id)
)
''')

# --- Administrador inicial (solo si la tabla está vacía) ---
cursor.execute("SELECT COUNT(*) FROM Usuarios")
if cursor.fetchone()[0] == 0:
    import secrets
    admin_pwd = os.environ.get('INIT_ADMIN_PASSWORD') or secrets.token_urlsafe(12)
    cursor.execute(
        "INSERT INTO Usuarios (nombre, correo, password, rol) VALUES (?, ?, ?, ?)",
        ('Admin General', 'admin@unah.edu.hn',
         generate_password_hash(admin_pwd), 'Administrador')
    )
    print("Usuario administrador inicial creado: admin@unah.edu.hn")
    if not os.environ.get('INIT_ADMIN_PASSWORD'):
        print(f"  Contraseña temporal generada: {admin_pwd}  (cámbiala al iniciar sesión)")
else:
    print("La base de datos ya tiene usuarios registrados.")

conexion.commit()
conexion.close()
print("Base de datos lista.")