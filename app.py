import logging
import pandas as pd
from base_datos import conectar, registrar, completar, listar, contar

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("gestor.log"),
        logging.StreamHandler()
    ]
)

def mostrar_tickets(conexion):
    filas = listar(conexion)
    if not filas:
        print("No hay tickets registrados.")
        return
    for t in filas:
        marca = " 🚨" if t[4] == "Alta" else ""
        print(f"#{t[0]} Hab. {t[1]} — {t[2]} [{t[3]}]{marca}")

def main():
    conexion = conectar()
    while True:
        print("\n=== Gestor de Tickets — Ingeniería ===")
        print("1. Registrar ticket")
        print("2. Completar ticket")
        print("3. Ver tickets")
        print("4. Reporte y salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            habitacion = input("Habitación: ")
            problema = input("Problema: ")
            urgente = input("¿Es urgente? (s/n): ").lower()
            prioridad = "Alta" if urgente == "s" else "Normal"
            nuevo_id = registrar(conexion, habitacion, problema, prioridad)
            logging.info(f"Ticket #{nuevo_id} creado: hab. {habitacion} — {problema} (prioridad {prioridad})")
        elif opcion == "2":
            habitacion = input("Habitación a completar: ")
            if completar(conexion, habitacion):
                logging.info(f"Ticket de la hab. {habitacion} completado")
            else:
                logging.warning(f"Sin ticket pendiente para la hab. {habitacion}")
        elif opcion == "3":
            mostrar_tickets(conexion)
        elif opcion == "4":
            break
        else:
            print("Opción no válida.")

    df = pd.read_sql_query("SELECT * FROM tickets", conexion)
    conexion.close()

    print("\n=== Reporte final ===")
    if df.empty:
        print("Sin tickets para reportar.")
    else:
        print(df)
        print("\n--- Por estado ---")
        print(df["estado"].value_counts())
        print("\n--- Por prioridad ---")
        print(df["prioridad"].value_counts())
        df.to_csv("reporte_tickets.csv", index=False)
        print("\nReporte guardado en reporte_tickets.csv")

if __name__ == "__main__":
    main()
