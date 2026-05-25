import psycopg2

DB_CONFIG = {
    "host": "localhost",
    "database": "tarea1",
    "user": "postgres",
    "password": "1234",
}

def conectar():
    return psycopg2.connect(**DB_CONFIG)

def crear_tabla():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alumno (
            id SERIAL PRIMARY KEY,
            carnet VARCHAR(15) UNIQUE NOT NULL,
            nombre VARCHAR(100) NOT NULL,
            apellido VARCHAR(100) NOT NULL,
            carrera VARCHAR(150),
            email VARCHAR(150),
            telefono VARCHAR(20),
            fecha_registro DATE DEFAULT CURRENT_DATE
        );
    """)

    conexion.commit()
    cursor.close()
    conexion.close()

def agregar_alumno():
    carnet = input("Carnet: ")
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    carrera = input("Carrera: ")
    email = input("Email: ")
    telefono = input("Telefono: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO alumno (carnet, nombre, apellido, carrera, email, telefono)
        VALUES (%s, %s, %s, %s, %s, %s)
    """, (carnet, nombre, apellido, carrera, email, telefono))

    conexion.commit()

    print("Alumno agregado correctamente.")

    cursor.close()
    conexion.close()

def modificar_alumno():
    carnet = input("Ingrese el carnet del alumno a modificar: ")

    nombre = input("Nuevo nombre: ")
    apellido = input("Nuevo apellido: ")
    carrera = input("Nueva carrera: ")
    email = input("Nuevo email: ")
    telefono = input("Nuevo telefono: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE alumno
        SET nombre = %s,
            apellido = %s,
            carrera = %s,
            email = %s,
            telefono = %s
        WHERE carnet = %s
    """, (nombre, apellido, carrera, email, telefono, carnet))

    conexion.commit()

    if cursor.rowcount > 0:
        print("Alumno modificado correctamente.")
    else:
        print("No se encontro un alumno con ese carnet.")

    cursor.close()
    conexion.close()

def listar_alumnos():
    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("""
        SELECT id, carnet, nombre, apellido, carrera, email, telefono, fecha_registro
        FROM alumno
        ORDER BY id
    """)

    alumnos = cursor.fetchall()

    if alumnos:
        for alumno in alumnos:
            print(alumno)
    else:
        print("No hay alumnos registrados.")

    cursor.close()
    conexion.close()

def eliminar_alumno():
    carnet = input("Ingrese el carnet del alumno a eliminar: ")

    conexion = conectar()
    cursor = conexion.cursor()

    cursor.execute("DELETE FROM alumno WHERE carnet = %s", (carnet,))
    conexion.commit()

    if cursor.rowcount > 0:
        print("Alumno eliminado correctamente.")
    else:
        print("No se encontro un alumno con ese carnet.")

    cursor.close()
    conexion.close()

def menu():
    while True:
        print("\n--- MENU CRUD ALUMNOS ---")
        print("1. Agregar alumno")
        print("2. Modificar alumno")
        print("3. Listar alumnos")
        print("4. Eliminar alumno")
        print("5. Salir")

        opcion = input("Seleccione una opcion: ")

        if opcion == "1":
            agregar_alumno()
        elif opcion == "2":
            modificar_alumno()
        elif opcion == "3":
            listar_alumnos()
        elif opcion == "4":
            eliminar_alumno()
        elif opcion == "5":
            print("Saliendo...")
            break
        else:
            print("Opcion invalida.")

if __name__ == "__main__":
    crear_tabla()
    menu()