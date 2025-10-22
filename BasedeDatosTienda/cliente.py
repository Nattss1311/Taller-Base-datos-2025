from modeloBD import conectar

class cliente:
    def __init__(self):
        self.conexion = conectar()

    def agregarCliente(self, nombre, apellido, email, historial):
        try:
            cursor = self.conexion.cursor()
            sql = "INSERT INTO cliente (nombreCliente, apellidoCliente, emailCliente, historialCliente) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (nombre, apellido, email, historial))
            self.conexion.commit()
            print("Cliente agregado correctamente.")
        except Exception as e:
            print(f"Error al agregar cliente: {e}")
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def consultarClientes(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM cliente")
            datos = cursor.fetchall() 
            print("Consulta de clientes exitosa.")
            return datos
        except Exception as e:
            print(f"Error al consultar clientes: {e}")
            return []
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def actualizarCliente(self, idCliente, nombre, apellido, email, historial):
        try:
            cursor = self.conexion.cursor()
            sql = "UPDATE cliente SET nombreCliente=%s, apellidoCliente=%s, emailCliente=%s, historialCliente=%s WHERE idCliente=%s"
            cursor.execute(sql, (nombre, apellido, email, historial, idCliente))
            self.conexion.commit()
            print("Cliente actualizado correctamente.")
        except Exception as e:
            print(f"Error al actualizar cliente: {e}")
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def eliminarCliente(self, idCliente):
        try:
            cursor = self.conexion.cursor()
            sql = "DELETE FROM cliente WHERE idCliente=%s"
            cursor.execute(sql, (idCliente,))
            self.conexion.commit()
            print("Cliente eliminado correctamente.")
        except Exception as e:
            print(f"Error al eliminar cliente: {e}")
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def totalComprasPorCliente(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT nombreCliente, SUM(historialCliente) FROM cliente GROUP BY nombreCliente")
            return cursor.fetchall()
        except Exception as e:
            print(f"Error al calcular total por cliente: {e}")
            return []
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def valorTotalCompras(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT SUM(historialCliente) FROM cliente")
            total = cursor.fetchone()[0]
            return total if total else 0
        except Exception as e:
            print(f"Error al calcular total de compras: {e}")
            return 0
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()