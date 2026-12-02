import sqlite3, os, sys, io, getpass
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
from werkzeug.security import generate_password_hash

db  = os.path.join(os.path.dirname(__file__), 'portafolio.db')
con = sqlite3.connect(db)
con.row_factory = sqlite3.Row

print("=== USUARIOS ACTUALES EN LA BASE DE DATOS ===")
usuarios = con.execute('SELECT id, nombre, correo, rol, password FROM Usuarios').fetchall()
for u in usuarios:
    pwd = u['password']
    formato = "HASH OK" if (pwd.startswith('pbkdf2:') or pwd.startswith('scrypt:')) else "TEXTO PLANO"
    print(f"  [{u['id']}] {u['correo']} | {u['rol']} | {formato}")

correo = input("\nCorreo de la cuenta a restablecer (Enter para salir): ").strip().lower()
if correo:
    nueva = getpass.getpass("Nueva contraseña (mín. 8 caracteres): ")
    if len(nueva) < 8:
        print("Error: la contraseña debe tener al menos 8 caracteres.")
    else:
        cur = con.execute("UPDATE Usuarios SET password=? WHERE correo=?", (generate_password_hash(nueva), correo))
        con.commit()
        if cur.rowcount:
            print(f"Contraseña actualizada correctamente para {correo}.")
        else:
            print("No se encontró ninguna cuenta con ese correo.")

con.close()
