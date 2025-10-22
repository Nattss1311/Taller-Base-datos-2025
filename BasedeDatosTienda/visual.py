import tkinter as Ventana
from producto import producto
from cliente import cliente

class visual :
    def __init__(self):
        self.producto = producto()
        self.cliente = cliente()
        self.formulario = " "

        self.entryIdP = " "
        self.entryNombreP = " "
        self.entryPrecioP = " "
        self.entryStockP = " "
        self.entryCategoriaP = " "

        self.entryIdC = " "
        self.entryNombreC = " "
        self.entryApellidoC = " "
        self.entryEmailC = " "
        self.entryHistorialC = " "

    def getIdP(self): return self.entryIdP.get()
    def getNombreP(self): return self.entryNombreP.get()
    def getPrecioP(self): return self.entryPrecioP.get()
    def getStockP(self): return self.entryStockP.get()
    def getCategoriaP(self): return self.entryCategoriaP.get()

    def setIdP(self, valor):
        self.entryIdP.delete(0, 'end')
        self.entryIdP.insert(0, valor)
    def setNombreP(self, valor):
        self.entryNombreP.delete(0, 'end')
        self.entryNombreP.insert(0, valor)
    def setPrecioP(self, valor):
        self.entryPrecioP.delete(0, 'end')
        self.entryPrecioP.insert(0, valor)
    def setStockP(self, valor):
        self.entryStockP.delete(0, 'end')
        self.entryStockP.insert(0, valor)
    def setCategoriaP(self, valor):
        self.entryCategoriaP.delete(0, 'end')
        self.entryCategoriaP.insert(0, valor)

    def getIdC(self): return self.entryIdC.get()
    def getNombreC(self): return self.entryNombreC.get()
    def getApellidoC(self): return self.entryApellidoC.get()
    def getEmailC(self): return self.entryEmailC.get()
    def getHistorialC(self): return self.entryHistorialC.get()

    def setIdC(self, valor):
        self.entryIdC.delete(0, 'end')
        self.entryIdC.insert(0, valor)
    def setNombreC(self, valor):
        self.entryNombreC.delete(0, 'end')
        self.entryNombreC.insert(0, valor)
    def setApellidoC(self, valor):
        self.entryApellidoC.delete(0, 'end')
        self.entryApellidoC.insert(0, valor)
    def setEmailC(self, valor):
        self.entryEmailC.delete(0, 'end')
        self.entryEmailC.insert(0, valor)
    def setHistorialC(self, valor):
        self.entryHistorialC.delete(0, 'end')
        self.entryHistorialC.insert(0, valor)

    def iniciarVentana(self):
        self.formulario = Ventana.Tk()
        self.formulario.title("Gestión Tienda - CRUD")
        self.formulario.geometry("900x700")
        self.formulario.configure(bg="#e6f4ff") 

        Ventana.Label(self.formulario, text="Bienvenido a su Tienda!!", font=("Arial", 20, "bold"), fg="#083d77").pack(pady=15)

        Ventana.Button(self.formulario, text=" Productos", bg="#1f77c0", fg="white", width=25, font=("Arial", 12), command=lambda: self.visualProductos()).pack(pady=5)
        Ventana.Button(self.formulario, text=" Clientes", bg="#0f6b8f", fg="white", width=25, font=("Arial", 12), command=lambda: self.visualcliente()).pack(pady=5)
        return self.formulario

    def visualProductos(self):
        ventana = Ventana.Toplevel()
        ventana.title("Módulo Productos")
        ventana.geometry("750x650")
        ventana.configure(bg="#0b5ea6")  

        Ventana.Label(ventana, text="GESTIÓN DE PRODUCTOS", font=("Arial", 18, "bold"), bg="#0b5ea6", fg="white").pack(pady=10)

        Ventana.Label(ventana, text="Nombre:", bg="#0b5ea6", fg="white").pack()
        self.entryNombreP = Ventana.Entry(ventana, width=40)
        self.entryNombreP.pack()

        Ventana.Label(ventana, text="Precio:", bg="#0b5ea6", fg="white").pack()
        self.entryPrecioP = Ventana.Entry(ventana, width=40)
        self.entryPrecioP.pack()

        Ventana.Label(ventana, text="Stock:", bg="#0b5ea6", fg="white").pack()
        self.entryStockP = Ventana.Entry(ventana, width=40)
        self.entryStockP.pack()

        Ventana.Label(ventana, text="Categoría:", bg="#0b5ea6", fg="white").pack()
        self.entryCategoriaP = Ventana.Entry(ventana, width=40)
        self.entryCategoriaP.pack()

        Ventana.Label(ventana, text="id para actualizar o eliminar:", bg="#0b5ea6", fg="white").pack()
        self.entryIdP = Ventana.Entry(ventana, width=20)
        self.entryIdP.pack()

        resultado = Ventana.Label(ventana, text="Esperando operación...", bg="#0b5ea6", fg="#dbefff", font=("Arial", 11))
        resultado.pack(pady=10)

        Ventana.Button(ventana, text="Agregar", bg="#66b3ff", fg="white", width=15, command=lambda: self.aggProducto(self.entryNombreP, self.entryPrecioP, self.entryStockP, self.entryCategoriaP, resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Consultar", bg="#1f77c0", fg="white", width=15, command=lambda: self.consultProductos(resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Actualizar", bg="#4fa8ff", fg="white", width=15, command=lambda: self.actualizarProducto(self.entryIdP, self.entryNombreP, self.entryPrecioP, self.entryStockP, self.entryCategoriaP, resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Eliminar", bg="#083d77", fg="white", width=15, command=lambda: self.eliminarProducto(self.entryIdP, resultado)).pack(pady=3)
        
        Ventana.Button(ventana, text="Valor total inventario", bg="#0f4c81", fg="white", width=25, command=lambda: self.valorInventario(resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Valor por categoría", bg="#2b6fa6", fg="white", width=25, command=lambda: self.valorPorCategoria(resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Productos con stock bajo (<5)", bg="#3a79a6", fg="white", width=30, command=lambda: self.productosStockBajo(resultado)).pack(pady=3)

    def aggProducto(self, nombre, precio, stock, categoria, label):
        try:
            self.producto.aggProducto(nombre.get(), float(precio.get()), int(stock.get()), categoria.get())
            label.config(text="Producto agregado correctamente")
        except:
            label.config(text="Error al agregar producto. Revise tipos de dato y conexión.")
        finally:
            self.setNombreP("")
            self.setPrecioP("")
            self.setStockP("")
            self.setCategoriaP("")

    def consultProductos(self, label):
        try:
            datos = self.producto.consultProductos()
            if datos:
                texto = "\n".join(str(fila) for fila in datos)
                label.config(text="ID, Nombre, Precio, Stock, Categoría:\n" + texto)
            else:
                label.config(text="No hay productos para mostrar.")
        except:
            label.config(text="Error al consultar productos.")

    def actualizarProducto(self, idp, nombre, precio, stock, categoria, label):
        try:
            self.producto.actualizarProducto(int(idp.get()), nombre.get(), float(precio.get()), int(stock.get()), categoria.get())
            label.config(text=f"Producto {idp.get()} actualizado")
        except:
            label.config(text="Error al actualizar producto. Asegure un ID y datos válidos.")
        finally:
            self.setIdP("")
            self.setNombreP("")
            self.setPrecioP("")
            self.setStockP("")
            self.setCategoriaP("")

    def eliminarProducto(self, idp, label):
        try:
            self.producto.eliminarProducto(int(idp.get()))
            label.config(text=f"Producto {idp.get()} eliminado")
        except:
            label.config(text="Error al eliminar producto. Asegure un ID válido.")
        finally:
            self.setIdP("")

    def valorInventario(self, label):
        try:
            total = self.producto.valorTotalInventario()
            label.config(text=f"Valor total del inventario: {total}")
        except:
            label.config(text="Error al calcular inventario.")

    def valorPorCategoria(self, label):
        try:
            datos = self.producto.valorPorCategoria()
            texto = "\n".join(f"Categoría: {d[0]} - Valor: {d[1]}" for d in datos)
            label.config(text="Valor Total por Categoría:\n" + texto)
        except:
            label.config(text="Error al calcular valor por categoría.")

    def productosStockBajo(self, label):
        try:
            datos = self.producto.productosStockBajo()
            if len(datos) == 0:
                label.config(text="No hay productos con stock bajo (<5)")
            else:
                texto = "\n".join(f"ID: {fila[0]}, Nombre: {fila[1]}, Stock: {fila[3]}" for fila in datos)
                label.config(text="Productos con Stock < 5:\n" + texto)
        except:
            label.config(text="Error al consultar stock bajo.")

    def visualcliente(self):
        ventana = Ventana.Toplevel()
        ventana.title("Módulo Clientes")
        ventana.geometry("750x650")
        ventana.configure(bg="#8c4ca8")  

        Ventana.Label(ventana, text="manejo de clientes", font=("Arial", 18, "bold"), fg="#310546" , bg="#8c4ca8").pack(pady=10)

        Ventana.Label(ventana, text="Nombre:", bg="#8e0196", fg="white").pack()
        self.entryNombreC = Ventana.Entry(ventana, width=40)
        self.entryNombreC.pack()

        Ventana.Label(ventana, text="Apellido:", bg="#8f3a82", fg="white").pack()
        self.entryApellidoC = Ventana.Entry(ventana, width=40)
        self.entryApellidoC.pack()

        Ventana.Label(ventana, text="Email:", bg="#6c2d6a", fg="white").pack()
        self.entryEmailC = Ventana.Entry(ventana, width=40)
        self.entryEmailC.pack()

        Ventana.Label(ventana, text="Historial de compras (Valor):", bg="#8f3a6e", fg="white").pack()
        self.entryHistorialC = Ventana.Entry(ventana, width=40)
        self.entryHistorialC.pack()

        Ventana.Label(ventana, text="ID para actualizar/eliminar:", bg="#CF26BC", fg="#4C1D46").pack()
        self.entryIdC = Ventana.Entry(ventana, width=20)
        self.entryIdC.pack()

        resultado = Ventana.Label(ventana, text="Esperando operación...", bg="#da00c0", fg="#4C1D46", font=("Arial", 11))
        resultado.pack(pady=10)

        Ventana.Button(ventana, text="Agregar", bg="#3E1739", fg="white", width=15, command=lambda: self.agregarCliente(self.entryNombreC, self.entryApellidoC, self.entryEmailC, self.entryHistorialC, resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Consultar", bg="#770167", fg="white", width=15, command=lambda: self.consultarClientes(resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Actualizar", bg="#E88DFE", fg="black", width=15, command=lambda: self.actualizarCliente(self.entryIdC, self.entryNombreC, self.entryApellidoC, self.entryEmailC, self.entryHistorialC, resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Eliminar", bg="#31115B", fg="white", width=15, command=lambda: self.eliminarCliente(self.entryIdC, resultado)).pack(pady=3)

        Ventana.Button(ventana, text="Valor total de compras", bg="#247C92", fg="white", width=25, command=lambda: self.totalCompras(resultado)).pack(pady=3)
        Ventana.Button(ventana, text="Total por cliente",bg="#1ECFF7", fg="black", width=25, command=lambda: self.totalPorCliente(resultado)).pack(pady=3)

    def agregarCliente(self, nombre, apellido, email, historial, label):
        try:
            self.cliente.agregarCliente(nombre.get(), apellido.get(), email.get(), float(historial.get()))
            label.config(text="Cliente agregado correctamente")
        except:
            label.config(text="Error al agregar cliente. Revise tipos de dato y conexión.")
        finally:
            self.setNombreC("")
            self.setApellidoC("")
            self.setEmailC("")
            self.setHistorialC("")

    def consultarClientes(self, label):
        try:
            datos = self.cliente.consultarClientes()
            if datos:
                texto = "\n".join(str(fila) for fila in datos)
                label.config(text="ID, Nombre, Apellido, Email, Historial:\n" + texto)
            else:
                label.config(text="No hay clientes para mostrar.")
        except:
            label.config(text="Error al consultar clientes.")

    def actualizarCliente(self, idc, nombre, apellido, email, historial, label):
        try:
            self.cliente.actualizarCliente(int(idc.get()), nombre.get(), apellido.get(), email.get(), float(historial.get()))
            label.config(text=f"Cliente {idc.get()} actualizado")
        except:
            label.config(text="Error al actualizar cliente. Asegure un ID y datos válidos.")
        finally:
            self.setIdC("")
            self.setNombreC("")
            self.setApellidoC("")
            self.setEmailC("")
            self.setHistorialC("")

    def eliminarCliente(self, idc, label):
        try:
            self.cliente.eliminarCliente(int(idc.get()))
            label.config(text=f"Cliente {idc.get()} eliminado")
        except:
            label.config(text="Error al eliminar cliente. Asegure un ID válido.")
        finally:
            self.setIdC("")

    def totalCompras(self, label):
        try:
            total = self.cliente.valorTotalCompras()
            label.config(text=f"Valor total de compras: {total}")
        except:
            label.config(text="Error al calcular total de compras.")

    def totalPorCliente(self, label):
        try:
            datos = self.cliente.totalComprasPorCliente()
            texto = "\n".join(f"Cliente: {d[0]} → Total: {d[1]}" for d in datos)
            label.config(text="Total de Compras por Cliente:\n" + texto)
        except:
            label.config(text="Error al calcular total por cliente.")


# Zona Principal#
if __name__ == "__main__":
    obj = visual()
    aux = obj.iniciarVentana()
    aux.mainloop()