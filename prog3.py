from tkinter import *  # Español: Importa todos los componentes de tkinter / English: Imports all tkinter components
from tkinter import messagebox  # Español: Importa cuadros de mensaje de tkinter / English: Imports tkinter message boxes
import sqlite3  # Español: Importa módulo para bases de datos SQLite / English: Imports SQLite database module
from tkinter import ttk  # Español: Importa widgets temáticos mejorados / English: Imports enhanced themed widgets
import tkinter as tk  # Español: Importa tkinter con alias alternativo / English: Imports tkinter with alternative alias
import random  # Español: Importa módulo para generar números aleatorios / English: Imports random number generation module

def crearBaseDatos():  # Español: Función para crear la base de datos inicial / English: Function to create initial database
    con = sqlite3.connect("tienda.db")  # Español: Conecta a (o crea) base de datos / English: Connects to (or creates) database
    cursor = con.cursor()  # Español: Crea cursor para ejecutar consultas SQL / English: Creates cursor to execute SQL queries
    cursor.execute("""CREATE TABLE IF NOT EXISTS productos(
                   id INTEGER PRIMARY KEY AUTOINCREMENT, 
                   codigo TEXT NOT NULL,
                   producto TEXT NOT NULL, 
                   precio REAL NOT NULL)""")  # Español: Crea tabla productos si no existe / English: Creates products table if not exists
    
    cursor.execute("""CREATE TABLE IF NOT EXISTS almacen(
                   id INTEGER PRIMARY KEY AUTOINCREMENT, 
                   codigoproducto TEXT NOT NULL,
                   stock INTEGER NOT NULL, 
                   descripcion TEXT NOT NULL)""")  # Español: Crea tabla almacen si no existe / English: Creates warehouse table if not exists

    # cursor.execute("SELECT * FROM usuarios WHERE usuario='admin'")
    # if not cursor.fetchone():
    #     cursor.execute("INSERT INTO usuarios (usuario,password) VALUES (?,?)",("admin","12345"))
    
    con.commit()  # Español: Guarda cambios en la base de datos / English: Saves changes to database
    con.close()  # Español: Cierra conexión a la base de datos / English: Closes database connection


class Principal():  # Español: Clase principal de la aplicación / English: Main application class
    def __init__(self, master):  # Español: Constructor de la clase principal / English: Main class constructor
        self.ven = master  # Español: Referencia a la ventana principal / English: Reference to main window
        self.ven.title('Practica 2 Parcial 3')  # Español: Establece título de ventana / English: Sets window title
        self.ven.geometry("550x400")  # Español: Configura tamaño inicial de ventana / English: Configures initial window size
        ancho = 550  # Español: Define ancho para centrado / English: Defines width for centering
        alto = 400  # Español: Define alto para centrado / English: Defines height for centering
        ventana_alto = self.ven.winfo_screenwidth()  # Español: Obtiene ancho de pantalla / English: Gets screen width
        ventana_ancho = self.ven.winfo_screenheight()  # Español: Obtiene alto de pantalla / English: Gets screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Español: Calcula posición X centrada / English: Calculates centered X position
        y = (ventana_ancho // 2) - (alto // 2)  # Español: Calcula posición Y centrada / English: Calculates centered Y position
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Español: Aplica geometría centrada / English: Applies centered geometry
        self.index = -1  # Español: Inicializa índice para selección de tabla / English: Initializes index for table selection

        
    def inicio(self):  # Español: Método para inicializar interfaz gráfica / English: Method to initialize GUI
        self.us=Label(self.ven, text=f"CRUD DE PRODUCTOS")  # Español: Crea etiqueta de título / English: Creates title label
        self.us.place(x=50,y=5)  # Español: Posiciona etiqueta de título / English: Positions title label
        Label(self.ven, text="Producto").place(y=30,x=10)  # Español: Etiqueta para campo producto / English: Label for product field
        self.producto = Entry(self.ven)  # Español: Campo de entrada para producto / English: Entry field for product
        self.producto.place(y=50,x=10)  # Español: Posiciona campo producto / English: Positions product field
        Label(self.ven, text="Descripcion").place(y=30,x=150)  # Español: Etiqueta para descripción / English: Label for description
        self.descripcion = Entry(self.ven)  # Español: Campo de entrada para descripción / English: Entry field for description
        self.descripcion.place(y=50,x=150)  # Español: Posiciona campo descripción / English: Positions description field
        Label(self.ven, text="Precio").place(y=30,x=290)  # Español: Etiqueta para precio / English: Label for price
        self.precio = Entry(self.ven)  # Español: Campo de entrada para precio / English: Entry field for price
        self.precio.place(y=50,x=290)  # Español: Posiciona campo precio / English: Positions price field
        Label(self.ven, text="Cantidad").place(y=30,x=420)  # Español: Etiqueta para cantidad / English: Label for quantity
        self.cantidad = Entry(self.ven)  # Español: Campo de entrada para cantidad / English: Entry field for quantity
        self.cantidad.place(y=50,x=420)  # Español: Posiciona campo cantidad / English: Positions quantity field
        columnas = ("ID","CODIGO","PRODUCTO","PRECIO","DESCRIPCION","STOCK")  # Español: Define nombres de columnas / English: Defines column names
        self.tabla = ttk.Treeview(self.ven, columns= columnas, show="headings")  # Español: Crea tabla Treeview / English: Creates Treeview table
        self.tabla.place(x=10, y=100, width=480,height=190)  # Español: Posiciona tabla en ventana / English: Positions table in window
        for col in columnas:  # Español: Itera sobre cada columna / English: Iterates over each column
            self.tabla.heading(col,text=col)  # Español: Establece encabezado de columna / English: Sets column heading
            self.tabla.column(col, anchor="center", width=30)  # Español: Configura propiedades de columna / English: Configures column properties
        scrolly = ttk.Scrollbar(self.ven,orient="vertical", command=self.tabla.yview)  # Español: Crea scrollbar vertical / English: Creates vertical scrollbar
        scrollx = ttk.Scrollbar(self.ven, orient="horizontal", command=self.tabla.xview)  # Español: Crea scrollbar horizontal / English: Creates horizontal scrollbar
        scrolly.place(x=480,y=90,height=200)  # Español: Posiciona scrollbar vertical / English: Positions vertical scrollbar
        scrollx.place(x=10,y=280, width=470)  # Español: Posiciona scrollbar horizontal / English: Positions horizontal scrollbar
        self.agregar = Button(self.ven, text="Agregar", width=10, state="normal", command=self.agregarproducto)  # Español: Botón agregar / English: Add button
        self.agregar.place(x=30,y=320)  # Español: Posiciona botón agregar / English: Positions add button
        self.modificar = Button(self.ven, text="Modificar", width=10, state="disabled", command=self.modificarproducto)  # Español: Botón modificar / English: Modify button
        self.modificar.place(x=120,y=320)  # Español: Posiciona botón modificar / English: Positions modify button
        self.eliminar = Button(self.ven, text="Eliminar", width=10, state="disabled", command=self.eliminarproducto)  # Español: Botón eliminar / English: Delete button
        self.eliminar.place(x=210,y=320)  # Español: Posiciona botón eliminar / English: Positions delete button
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionfila)  # Español: Vincula evento de selección / English: Binds selection event
        self.mostrarDatos()  # Español: Muestra datos iniciales en tabla / English: Shows initial data in table


    def modificarproducto(self):  # Español: Método para modificar producto existente / English: Method to modify existing product
        try:  # Español: Intenta obtener selección actual / English: Attempts to get current selection
            self.index = self.tabla.selection()[0]  # Español: Obtiene índice de fila seleccionada / English: Gets selected row index
        except:  # Español: Si no hay selección, regresa / English: If no selection, returns
            return
        valores = self.tabla.item(self.index,"values")  # Español: Obtiene valores de fila seleccionada / English: Gets values from selected row
        id = valores[0]  # Español: Extrae ID de producto / English: Extracts product ID
        pro = self.producto.get()  # Español: Obtiene texto de campo producto / English: Gets text from product field
        pre = self.precio.get()  # Español: Obtiene texto de campo precio / English: Gets text from price field
        des = self.descripcion.get()  # Español: Obtiene texto de campo descripción / English: Gets text from description field
        can = self.cantidad.get()  # Español: Obtiene texto de campo cantidad / English: Gets text from quantity field
        if len(pro) != 0 and len(pre) != 0 and len(des)!= 0 and len(can)!= 0:  # Español: Verifica campos no vacíos / English: Checks non-empty fields
            codigo = pro[:2].upper() + str(random.randint(0,100)) + des[0].upper()  # Español: Genera nuevo código / English: Generates new code
            con = sqlite3.connect("tienda.db")  # Español: Conecta a base de datos / English: Connects to database
            cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
            cursor.execute("UPDATE productos SET codigo=?, producto=?, precio=? WHERE id=?",(codigo,pro,pre,id))  # Español: Actualiza tabla productos / English: Updates products table
            cursor.execute("UPDATE almacen SET codigoproducto=?, stock=?, descripcion=? WHERE id=?",(codigo,can,des,id))  # Español: Actualiza tabla almacen / English: Updates warehouse table
            con.commit()  # Español: Guarda cambios / English: Saves changes
            con.close()  # Español: Cierra conexión / English: Closes connection
            self.limpiarcajas()  # Español: Limpia campos de entrada / English: Clears input fields
            self.actulizartable()  # Español: Actualiza tabla de visualización / English: Updates display table
            self.agregar.config(state="normal")  # Español: Habilita botón agregar / English: Enables add button
            self.modificar.config(state="disabled")  # Español: Deshabilita botón modificar / English: Disables modify button
            self.eliminar.config(state="disabled")  # Español: Deshabilita botón eliminar / English: Disables delete button
        else:  # Español: Si faltan datos / English: If data is missing
            messagebox.showinfo("Erro","Faltan datos")  # Español: Muestra mensaje de error / English: Shows error message



    def eliminarproducto(self):  # Español: Método para eliminar producto / English: Method to delete product
        try:  # Español: Intenta obtener selección actual / English: Attempts to get current selection
            self.index = self.tabla.selection()[0]  # Español: Obtiene índice de fila seleccionada / English: Gets selected row index
        except:  # Español: Si no hay selección, regresa / English: If no selection, returns
            return
        valores = self.tabla.item(self.index,"values")  # Español: Obtiene valores de fila seleccionada / English: Gets values from selected row
        id = valores[0]  # Español: Extrae ID de producto / English: Extracts product ID
        con = sqlite3.connect("tienda.db")  # Español: Conecta a base de datos / English: Connects to database
        cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
        cursor.execute("DELETE FROM productos WHERE id=?",(id))  # Español: Elimina de tabla productos / English: Deletes from products table
        cursor.execute("DELETE FROM almacen WHERE id=?",(id))  # Español: Elimina de tabla almacen / English: Deletes from warehouse table
        con.commit()  # Español: Guarda cambios / English: Saves changes
        con.close()  # Español: Cierra conexión / English: Closes connection
        self.actulizartable()  # Español: Actualiza tabla de visualización / English: Updates display table
        self.limpiarcajas()  # Español: Limpia campos de entrada / English: Clears input fields
        self.agregar.config(state="normal")  # Español: Habilita botón agregar / English: Enables add button
        self.modificar.config(state="disabled")  # Español: Deshabilita botón modificar / English: Disables modify button
        self.eliminar.config(state="disabled")  # Español: Deshabilita botón eliminar / English: Disables delete button

    def seleccionfila(self, event):  # Español: Maneja selección de fila en tabla / English: Handles row selection in table
        self.limpiarcajas()  # Español: Limpia campos antes de llenar / English: Clears fields before filling
        try:  # Español: Intenta obtener selección / English: Attempts to get selection
            self.index = self.tabla.selection()[0]  # Español: Obtiene índice de fila seleccionada / English: Gets selected row index
        except:  # Español: Si no hay selección, regresa / English: If no selection, returns
            return
        valores = self.tabla.item(self.index,"values")  # Español: Obtiene valores de fila / English: Gets row values
        self.producto.insert(0,valores[2])  # Español: Inserta producto en campo / English: Inserts product into field
        self.precio.insert(0,valores[3])  # Español: Inserta precio en campo / English: Inserts price into field
        self.descripcion.insert(0,valores[4])  # Español: Inserta descripción en campo / English: Inserts description into field
        self.cantidad.insert(0,valores[5])  # Español: Inserta cantidad en campo / English: Inserts quantity into field
        self.agregar.config(state="disabled")  # Español: Deshabilita botón agregar / English: Disables add button
        self.modificar.config(state="normal")  # Español: Habilita botón modificar / English: Enables modify button
        self.eliminar.config(state="normal")  # Español: Habilita botón eliminar / English: Enables delete button
        


    def mostrarDatos(self):  # Español: Método para mostrar datos en tabla / English: Method to display data in table
        con = sqlite3.connect("tienda.db")  # Español: Conecta a base de datos / English: Connects to database
        cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
        cursor.execute("""
            SELECT productos.id,
                    productos.codigo,
                    productos.producto,
                    productos.precio,
                    almacen.descripcion,
                    almacen.stock
            FROM productos
            INNER JOIN almacen
            ON productos.codigo = almacen.codigoproducto
        """
        )  # Español: Consulta uniendo ambas tablas / English: Query joining both tables
        # datos = cursor.fetchall()
        # print(datos)
        for i in cursor.fetchall():  # Español: Itera sobre resultados / English: Iterates over results
            self.tabla.insert("",END,values=i)  # Español: Inserta fila en tabla / English: Inserts row into table
        con.commit()  # Español: Guarda cambios (aunque es solo lectura) / English: Saves changes (though read-only)
        con.close()  # Español: Cierra conexión / English: Closes connection
        


    def verificar(self):  # Español: Verifica si producto ya existe / English: Checks if product already exists
        p = self.producto.get()  # Español: Obtiene nombre de producto / English: Gets product name
        d = self.descripcion.get()  # Español: Obtiene descripción / English: Gets description
        pr = self.precio.get()  # Español: Obtiene precio / English: Gets price
        s = self.cantidad.get()  # Español: Obtiene stock / English: Gets stock
        if len(p)!=0 and len(d)!=0 and len(pr)!= 0 and len(s)!= 0:  # Español: Verifica campos no vacíos / English: Checks non-empty fields
            con = sqlite3.connect("tienda.db")  # Español: Conecta a base de datos / English: Connects to database
            cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
            #cursor.execute("SELECT * FROM productos WHERE producto=?",(p,))
            cursor.execute("""
                SELECT productos.*, almacen.*
                FROM productos
                JOIN almacen ON productos.codigo = almacen.codigoproducto
                WHERE productos.producto = ? AND almacen.descripcion = ?
            """, (p, d))  # Español: Consulta combinada para verificar existencia / English: Combined query to check existence
            resultado = cursor.fetchone()  # Español: Obtiene primer resultado / English: Gets first result
            con.commit()  # Español: Guarda cambios / English: Saves changes
            cursor.close()  # Español: Cierra cursor / English: Closes cursor
            print(resultado)  # Español: Imprime resultado (debug) / English: Prints result (debug)
            if not resultado:  # Español: Si no hay resultado / English: If no result
                return False  # Español: Retorna False (no existe) / English: Returns False (doesn't exist)
            else:  # Español: Si existe / English: If exists
                return resultado[0]  # Español: Retorna ID del producto / English: Returns product ID

    def agregarproducto(self):  # Español: Método para agregar nuevo producto / English: Method to add new product
        if self.verificar():  # Español: Verifica si producto ya existe / English: Checks if product already exists
            id = self.verificar()  # Español: Obtiene ID del producto existente / English: Gets ID of existing product
            print(id)  # Español: Imprime ID (debug) / English: Prints ID (debug)
            #messagebox.showinfo("Mensaje","Ya existe")
            p = self.producto.get()  # Español: Obtiene nombre de producto / English: Gets product name
            d = self.descripcion.get()  # Español: Obtiene descripción / English: Gets description
            pr = self.precio.get()  # Español: Obtiene precio / English: Gets price
            s = self.cantidad.get()  # Español: Obtiene stock / English: Gets stock
            if len(p)!=0 and len(d)!=0 and len(pr)!= 0 and len(s)!= 0:  # Español: Verifica campos no vacíos / English: Checks non-empty fields
                con = sqlite3.connect("tienda.db")  # Español: Conecta a base de datos / English: Connects to database
                cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
                cursor.execute("UPDATE productos SET precio=? WHERE producto=?",(pr,p))  # Español: Actualiza precio del producto / English: Updates product price
                #cursor.execute("UPDATE almacen SET stock=?, descripcion=? WHERE id=?",(s,d,id))
                cursor.execute("UPDATE almacen SET stock=? WHERE descripcion=?",(s,d))  # Español: Actualiza stock en almacén / English: Updates stock in warehouse
                con.commit()  # Español: Guarda cambios / English: Saves changes
                con.close()  # Español: Cierra conexión / English: Closes connection
                self.limpiarcajas()  # Español: Limpia campos de entrada / English: Clears input fields
                self.actulizartable()  # Español: Actualiza tabla de visualización / English: Updates display table
                
        else:  # Español: Si producto no existe / English: If product doesn't exist
            prf = 0.0  # Español: Inicializa variable para precio float / English: Initializes variable for float price
            st = 0  # Español: Inicializa variable para stock entero / English: Initializes variable for integer stock
            p = self.producto.get()  # Español: Obtiene nombre de producto / English: Gets product name
            d = self.descripcion.get()  # Español: Obtiene descripción / English: Gets description
            pr = self.precio.get()  # Español: Obtiene precio como texto / English: Gets price as text
            s = self.cantidad.get()  # Español: Obtiene stock como texto / English: Gets stock as text
            if len(p)!=0 and len(d)!=0 and len(pr)!= 0 and len(s)!= 0:  # Español: Verifica campos no vacíos / English: Checks non-empty fields
                prf = float(pr)  # Español: Convierte precio a número decimal / English: Converts price to decimal number
                st = int(s)  # Español: Convierte stock a número entero / English: Converts stock to integer number
                codigo = p[:2].upper() + str(random.randint(0,100)) + d[0].upper()  # Español: Genera código único / English: Generates unique code
                con = sqlite3.connect("tienda.db")  # Español: Conecta a base de datos / English: Connects to database
                cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
                cursor.execute("INSERT INTO productos (codigo,producto,precio) VALUES (?,?,?)",(codigo, p,prf))  # Español: Inserta en tabla productos / English: Inserts into products table
                cursor.execute("INSERT INTO almacen (codigoproducto,descripcion,stock) VALUES (?,?,?)",(codigo,d,st))  # Español: Inserta en tabla almacén / English: Inserts into warehouse table
                con.commit()  # Español: Guarda cambios / English: Saves changes
                con.close()  # Español: Cierra conexión / English: Closes connection
                self.actulizartable()  # Español: Actualiza tabla de visualización / English: Updates display table
                self.limpiarcajas()  # Español: Limpia campos de entrada / English: Clears input fields
            else:  # Español: Si faltan datos / English: If data is missing
                messagebox.showerror("ERROR","Faltan datos")  # Español: Muestra mensaje de error / English: Shows error message

    def limpiarcajas(self):  # Español: Limpia todos los campos de entrada / English: Clears all input fields
        self.producto.delete(0,END)  # Español: Limpia campo producto / English: Clears product field
        self.precio.delete(0,END)  # Español: Limpia campo precio / English: Clears price field
        self.descripcion.delete(0,END)  # Español: Limpia campo descripción / English: Clears description field
        self.cantidad.delete(0,END)  # Español: Limpia campo cantidad / English: Clears quantity field

    def actulizartable(self):  # Español: Actualiza la tabla de visualización / English: Updates display table
        for i in self.tabla.get_children():  # Español: Itera sobre todas las filas / English: Iterates over all rows
                self.tabla.delete(i)  # Español: Elimina cada fila / English: Deletes each row
        self.mostrarDatos()  # Español: Vuelve a cargar datos / English: Reloads data


if __name__=='__main__':  # Español: Punto de entrada principal del programa / English: Main program entry point
    crearBaseDatos()  # Español: Crea base de datos al inicio / English: Creates database at start
    master = Tk()  # Español: Crea ventana principal de tkinter / English: Creates tkinter main window
    app = Principal(master)  # Español: Instancia la aplicación principal / English: Instantiates main application
    app.inicio()  # Español: Inicializa la interfaz de usuario / English: Initializes user interface
    master.mainloop()  # Español: Inicia bucle principal de eventos / English: Starts main event loop