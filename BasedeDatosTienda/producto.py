from modeloBD import conectar

class producto:
    def __init__(self):
        self.conexion = conectar()

    def aggProducto(self, nombreProducto, precioProducto, stockProducto, categoriaProducto):
        try:
            cursor = self.conexion.cursor()
            sql = "INSERT INTO producto (nombreProducto, precioProducto, stockProducto, categoriaProducto) VALUES (%s, %s, %s, %s)"
            cursor.execute(sql, (nombreProducto, precioProducto, stockProducto, categoriaProducto))
            self.conexion.commit()
            print("Producto agregado correctamente.")
        except Exception as e:
            print(f"Error al agregar producto: {e}")
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def consultProducto(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM producto")
            datos = cursor.fetchall() 
            print("Consulta realizada correctamente.")
            return datos
        except Exception as e:
            print(f"Error al consultar productos: {e}")
            return []
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def actualizarProducto(self, idProducto, nombre, precio, stock, categoria):
        try:
            cursor = self.conexion.cursor()
            sql = "UPDATE producto SET nombreProducto=%s, precioProducto=%s, stockProducto=%s, categoriaProducto=%s WHERE idProducto=%s"
            cursor.execute(sql, (nombre, precio, stock, categoria, idProducto))
            self.conexion.commit()
            print("Producto actualizado correctamente.")
        except Exception as e:
            print(f"Error al actualizar producto: {e}")
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def eliminarProducto(self, idProducto):
        try:
            cursor = self.conexion.cursor()
            sql = "DELETE FROM producto WHERE idProducto=%s"
            cursor.execute(sql, (idProducto,))
            self.conexion.commit()
            print("Producto eliminado correctamente.")
        except Exception as e:
            print(f"Error al eliminar producto: {e}")
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def valorTotalInventario(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT SUM(precioProducto * stockProducto) FROM producto")
            total = cursor.fetchone()[0]
            print("Cálculo de inventario realizado.")
            return total if total else 0
        except Exception as e:
            print(f"Error al calcular inventario: {e}")
            return 0
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()
        
    def valorPorCategoria(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT categoriaProducto, SUM(precioProducto * stockProducto) FROM producto GROUP BY categoriaProducto")
            return cursor.fetchall()
        except Exception as e:
            print(f"Error al calcular valor por categoría: {e}")
            return []
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()

    def productosStockBajo(self):
        try:
            cursor = self.conexion.cursor()
            cursor.execute("SELECT * FROM producto WHERE stockProducto < 5")
            return cursor.fetchall()
        except Exception as e:
            print(f"Error al consultar stock bajo: {e}")
            return []
        finally:
            if 'cursor' in locals() and cursor:
                cursor.close()