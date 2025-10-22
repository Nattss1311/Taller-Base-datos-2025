#nuestra conexion con la base de datos que es infotienda
import mysql.connector

def conectar():
    try:
        conexion = mysql.connector.connect(host = "localhost", database = "infotienda", user = "root", password = "")
        if conexion.is_connected():
            print("conectado")
        else:
            print("error en el proceso")
        return conexion
    except mysql.connector.Error as err:
        print(f"Error de conexión a la base de datos: {err}")
        return None