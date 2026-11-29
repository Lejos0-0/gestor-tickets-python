import sqlite3

def conectar(ruta="tickets.db"):
    conexion = sqlite3.connect(ruta)
    conexion.execute("""
    CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        habitacion TEXT,
        problema TEXT,
        estado TEXT,
        prioridad TEXT DEFAULT 'Normal'
    )
    """)
    conexion.commit()
    return conexion

def registrar(conexion, habitacion, problema, prioridad="Normal"):
    cursor = conexion.execute(
        "INSERT INTO tickets (habitacion, problema, estado, prioridad) VALUES (?, ?, ?, ?)",
        (habitacion, problema, "Pendiente", prioridad)
    )
    conexion.commit()
    return cursor.lastrowid

def completar(conexion, habitacion):
    cursor = conexion.execute(
        "UPDATE tickets SET estado = ? WHERE habitacion = ? AND estado = ?",
        ("Completado", habitacion, "Pendiente")
    )
    conexion.commit()
    return cursor.rowcount > 0

def listar(conexion):
    return conexion.execute("SELECT * FROM tickets").fetchall()

def contar(conexion, estado):
    cursor = conexion.execute(
        "SELECT COUNT(*) FROM tickets WHERE estado = ?", (estado,)
    )
    return cursor.fetchone()[0]
