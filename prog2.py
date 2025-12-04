from tkinter import *  # Español: Importa todos los componentes de tkinter / English: Imports all tkinter components
from tkinter import messagebox  # Español: Importa cuadros de mensaje de tkinter / English: Imports tkinter message boxes
from tkinter import ttk  # Español: Importa widgets temáticos mejorados / English: Imports enhanced themed widgets
import tkinter as tk  # Español: Importa tkinter con alias 'tk' / English: Imports tkinter with alias 'tk'
import sqlite3  # Español: Importa módulo para bases de datos SQLite / English: Imports SQLite database module

def crearBaseDatos():  # Español: Función para crear base de datos inicial / English: Function to create initial database
    con = sqlite3.connect("usuarios.db")  # Español: Conecta a (o crea) base de datos / English: Connects to (or creates) database
    cursor = con.cursor()  # Español: Crea cursor para ejecutar consultas SQL / English: Creates cursor to execute SQL queries

    cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   usuario TEXT NOT NULL, password TEXT NOT NULL)""")  # Español: Crea tabla usuarios si no existe / English: Creates users table if not exists
    cursor.execute("SELECT * FROM usuarios WHERE usuario='admin'")  # Español: Verifica si usuario admin existe / English: Checks if admin user exists
    if not cursor.fetchone():  # Español: Si no existe el admin / English: If admin doesn't exist
        cursor.execute("INSERT INTO usuarios (usuario,password) VALUES (?,?)",("admin","12345"))  # Español: Inserta usuario admin por defecto / English: Inserts default admin user

    con.commit()  # Español: Guarda cambios en base de datos / English: Saves changes to database
    con.close()  # Español: Cierra conexión a base de datos / English: Closes database connection

class Principal():  # Español: Clase principal para ventana de login / English: Main class for login window
    def __init__(self, master):  # Español: Constructor de la clase Principal / English: Constructor of Principal class
        self.ven = master  # Español: Guarda referencia a ventana principal / English: Stores reference to main window
        self.ven.title('Practica 2 Parcial 3')  # Español: Establece título de ventana / English: Sets window title
        ancho = 250  # Español: Define ancho de ventana / English: Defines window width
        alto = 200  # Español: Define alto de ventana / English: Defines window height
        ventana_alto = self.ven.winfo_screenwidth()  # Español: Obtiene ancho total de pantalla / English: Gets total screen width
        ventana_ancho = self.ven.winfo_screenheight()  # Español: Obtiene alto total de pantalla / English: Gets total screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Español: Calcula posición X centrada / English: Calculates centered X position
        y = (ventana_ancho // 2) - (alto // 2)  # Español: Calcula posición Y centrada / English: Calculates centered Y position
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Español: Configura tamaño y posición de ventana / English: Configures window size and position

    def inicio(self):  # Español: Método para inicializar interfaz de login / English: Method to initialize login interface
        Label(self.ven,text="Usuario").place(x=50,y=20)  # Español: Crea etiqueta "Usuario" / English: Creates "Usuario" label
        self.n1 = Entry(self.ven)  # Español: Crea campo de entrada para usuario / English: Creates entry field for username
        self.n1.place(x=50,y=50)  # Español: Posiciona campo de usuario / English: Positions username field
        Label(self.ven,text="Password").place(x=50,y=75)  # Español: Crea etiqueta "Password" / English: Creates "Password" label
        self.n2 = Entry(self.ven, show="*")  # Español: Crea campo de entrada para contraseña (oculta texto) / English: Creates entry field for password (hides text)
        self.n2.place(x=50,y=100)  # Español: Posiciona campo de contraseña / English: Positions password field
        Button(self.ven,text="Validar", width=10, command=self.enviar).place(x=30,y=140)  # Español: Botón para validar credenciales / English: Button to validate credentials
        Button(self.ven,text="Cerrar", width=10, command=self.cerrar).place(x=150,y=140)  # Español: Botón para cerrar aplicación / English: Button to close application

    def enviar(self):  # Español: Método para validar credenciales / English: Method to validate credentials
        u = self.n1.get()  # Español: Obtiene texto de campo usuario / English: Gets text from username field
        p = self.n2.get()  # Español: Obtiene texto de campo contraseña / English: Gets text from password field
        #revisar en la base de datos si existe el usuario
        con = sqlite3.connect("usuarios.db")  # Español: Conecta a base de datos / English: Connects to database
        cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
        cursor.execute("SELECT * FROM usuarios WHERE usuario=? and password=?",(u,p))  # Español: Consulta usuario y contraseña / English: Queries username and password
        resultado = cursor.fetchone()  # Español: Obtiene primer resultado / English: Gets first result
        con.close()  # Español: Cierra conexión a base de datos / English: Closes database connection
        if resultado:  # Español: Si las credenciales son correctas / English: If credentials are correct
        #if u == 'admin' and p == '12345':
            self.n1.delete(0,END)  # Español: Limpia campo usuario / English: Clears username field
            self.n2.delete(0,END)  # Español: Limpia campo contraseña / English: Clears password field
            self.ven.withdraw() #Ocultar  # Español: Oculta ventana de login / English: Hides login window
            otra = Toplevel(self.ven)  # Español: Crea nueva ventana secundaria / English: Creates new secondary window
            Ventanados(otra, self.ven, u)  # Español: Instancia ventana de administración / English: Instantiates management window
        else:  # Español: Si credenciales son incorrectas / English: If credentials are incorrect
            messagebox.showerror("Error","Datos incorrectos")  # Español: Muestra mensaje de error / English: Shows error message
            self.n1.delete(0,END)  # Español: Limpia campo usuario / English: Clears username field
            self.n2.delete(0,END)  # Español: Limpia campo contraseña / English: Clears password field

    def cerrar(self):  # Español: Método para cerrar aplicación / English: Method to close application
        self.ven.destroy()  # Español: Destruye ventana principal / English: Destroys main window

class Ventanados():  # Español: Clase para ventana de administración / English: Class for management window
    def __init__(self, master, ven, u):  # Español: Constructor de Ventanados / English: Ventanados constructor
        self.dos = master  # Español: Guarda referencia a ventana secundaria / English: Stores reference to secondary window
        self.dos.title('Practica 1 Parcial 3')  # Español: Establece título de ventana / English: Sets window title
        ancho = 550  # Español: Define ancho de ventana / English: Defines window width
        alto = 320  # Español: Define alto de ventana / English: Defines window height
        ventana_alto = self.dos.winfo_screenwidth()  # Español: Obtiene ancho de pantalla / English: Gets screen width
        ventana_ancho = self.dos.winfo_screenheight()  # Español: Obtiene alto de pantalla / English: Gets screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Español: Calcula posición X centrada / English: Calculates centered X position
        y = (ventana_ancho // 2) - (alto // 2)  # Español: Calcula posición Y centrada / English: Calculates centered Y position
        self.dos.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Español: Configura tamaño y posición de ventana / English: Configures window size and position
        self.ven = ven  # Español: Guarda referencia a ventana de login / English: Stores reference to login window
        self.usuariologin = u  # Español: Guarda nombre de usuario logueado / English: Stores logged-in username
        self.us = Label(self.dos, text="")  # Español: Crea etiqueta para mensaje de bienvenida / English: Creates label for welcome message
        self.us.place(x=400,y=5)  # Español: Posiciona etiqueta de bienvenida / English: Positions welcome label
        self.us.config(text=f'Bienvenido \n {self.usuariologin}')  # Español: Configura texto de bienvenida / English: Configures welcome text
        self.mostrar()  # Español: Llama método para mostrar controles / English: Calls method to show controls
        self.mostrartable()  # Español: Llama método para mostrar tabla / English: Calls method to show table
        self.menus = tk.Menu(self.dos) #tk es el objeto de la libreria Tkinter  # Español: Crea barra de menú / English: Creates menu bar
        self.dos.config(menu=self.menus)  # Español: Configura ventana con barra de menú / English: Configures window with menu bar
        self.archivo = tk.Menu(self.menus, tearoff=0)  # Español: Crea menú "Archivo" / English: Creates "File" menu
        self.archivo.add_command(label="Agregar",command=self.crearusuario)  # Español: Añade opción "Agregar" / English: Adds "Add" option
        self.indexAgregar = self.archivo.index("end")  # Español: Guarda índice de opción "Agregar" / English: Saves index of "Add" option
        self.archivo.add_command(label="Modificar",command=self.modificarusuario)  # Español: Añade opción "Modificar" / English: Adds "Modify" option
        self.indexModificar = self.archivo.index("end")  # Español: Guarda índice de opción "Modificar" / English: Saves index of "Modify" option
        self.archivo.add_command(label="Eliminar",command=self.eliminarusuario)  # Español: Añade opción "Eliminar" / English: Adds "Delete" option
        self.indexEliminar = self.archivo.index("end")  # Español: Guarda índice de opción "Eliminar" / English: Saves index of "Delete" option
        self.archivo.add_command(label="Salir",command=self.salir)  # Español: Añade opción "Salir" / English: Adds "Exit" option
        self.menus.add_cascade(label="Archivo", menu=self.archivo)  # Español: Añade menú "Archivo" a barra de menú / English: Adds "File" menu to menu bar
        self.archivo.entryconfigure(self.indexAgregar, state="disable")  # Español: Deshabilita opción "Agregar" inicialmente / English: Initially disables "Add" option
        self.archivo.entryconfigure(self.indexModificar, state="disable")  # Español: Deshabilita opción "Modificar" inicialmente / English: Initially disables "Modify" option
        self.archivo.entryconfigure(self.indexModificar, state="disable")  # Español: Deshabilita opción "Eliminar" inicialmente / English: Initially disables "Delete" option
        self.index = -1  # Español: Inicializa índice para selección de tabla / English: Initializes index for table selection
        self.roles()  # Español: Configura permisos según rol de usuario / English: Configures permissions based on user role
    
    def roles(self):  # Español: Configura estado de opciones de menú según rol / English: Configures menu options state based on role
        if self.usuariologin == "admin":  # Español: Si usuario es admin / English: If user is admin
            self.archivo.entryconfigure(self.indexAgregar, state="normal")  # Español: Habilita opción "Agregar" / English: Enables "Add" option
            self.archivo.entryconfigure(self.indexModificar, state="normal")  # Español: Habilita opción "Modificar" / English: Enables "Modify" option
            self.archivo.entryconfigure(self.indexEliminar, state="normal")  # Español: Habilita opción "Eliminar" / English: Enables "Delete" option
        elif self.usuariologin == "Supervisor" or self.usuariologin == "supervisor":  # Español: Si usuario es supervisor / English: If user is supervisor
            self.archivo.entryconfigure(self.indexAgregar, state="normal")  # Español: Habilita solo "Agregar" / English: Enables only "Add"
            self.archivo.entryconfigure(self.indexModificar, state="disable")  # Español: Deshabilita "Modificar" / English: Disables "Modify"
            self.archivo.entryconfigure(self.indexEliminar, state="disable")  # Español: Deshabilita "Eliminar" / English: Disables "Delete"
        elif self.usuariologin == "Jefe de area" or self.usuariologin == "jefe de area":  # Español: Si usuario es jefe de área / English: If user is area manager
            self.archivo.entryconfigure(self.indexAgregar, state="disable")  # Español: Deshabilita "Agregar" / English: Disables "Add"
            self.archivo.entryconfigure(self.indexModificar, state="normal")  # Español: Habilita solo "Modificar" / English: Enables only "Modify"
            self.archivo.entryconfigure(self.indexEliminar, state="disable")  # Español: Deshabilita "Eliminar" / English: Disables "Delete"

    def seleccionfila(self,event):  # Español: Maneja selección de fila en tabla / English: Handles row selection in table
        try:  # Español: Intenta obtener selección / English: Attempts to get selection
            self.index = self.tabla.selection()[0]  # Español: Obtiene índice de fila seleccionada / English: Gets selected row index
        except:  # Español: Si no hay selección, regresa / English: If no selection, returns
            return
        
        valores = self.tabla.item(self.index,"values")  # Español: Obtiene valores de fila seleccionada / English: Gets values from selected row
        self.usuario.delete(0,END)  # Español: Limpia campo usuario / English: Clears username field
        self.password.delete(0,END)  # Español: Limpia campo contraseña / English: Clears password field
        self.usuario.insert(0,valores[1])  # Español: Inserta usuario seleccionado en campo / English: Inserts selected username into field
        self.password.insert(0,valores[2])  # Español: Inserta contraseña seleccionada en campo / English: Inserts selected password into field

    def modificarusuario(self):  # Español: Método para modificar usuario existente / English: Method to modify existing user
        try:  # Español: Intenta obtener selección actual / English: Attempts to get current selection
            self.index = self.tabla.selection()[0]  # Español: Obtiene índice de fila seleccionada / English: Gets selected row index
        except:  # Español: Si no hay selección, muestra error / English: If no selection, shows error
            messagebox.showerror("Error","Elige una fila")  # Español: Muestra mensaje de error / English: Shows error message
            return
        valores = self.tabla.item(self.index,"values")  # Español: Obtiene valores de fila seleccionada / English: Gets values from selected row
        id = valores[0]  # Español: Extrae ID de usuario / English: Extracts user ID
        #sql
        if len(self.usuario.get()) != 0 and len(self.password.get()) != 0:  # Español: Verifica campos no vacíos / English: Checks non-empty fields
            u = self.usuario.get()  # Español: Obtiene nuevo nombre de usuario / English: Gets new username
            p = self.password.get()  # Español: Obtiene nueva contraseña / English: Gets new password
            con = sqlite3.connect("usuarios.db")  # Español: Conecta a base de datos / English: Connects to database
            cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
            cursor.execute("UPDATE usuarios SET usuario=?, password=? WHERE id=?",(u,p,id))  # Español: Actualiza usuario en base de datos / English: Updates user in database
            con.commit()  # Español: Guarda cambios / English: Saves changes
            con.close()  # Español: Cierra conexión / English: Closes connection
            self.actualizartable()  # Español: Actualiza tabla de visualización / English: Updates display table
            self.borrarDatos("Usuario actualizado correctamente")  # Español: Limpia campos y muestra mensaje / English: Clears fields and shows message

        else:  # Español: Si faltan datos / English: If data is missing
            messagebox.showerror("Error","Faltan datos")  # Español: Muestra mensaje de error / English: Shows error message

    def eliminarusuario(self):  # Español: Método para eliminar usuario / English: Method to delete user
        try:  # Español: Intenta obtener selección actual / English: Attempts to get current selection
            self.index = self.tabla.selection()[0]  # Español: Obtiene índice de fila seleccionada / English: Gets selected row index
        except:  # Español: Si no hay selección, muestra error / English: If no selection, shows error
            messagebox.showerror("Error","Elige una fila")  # Español: Muestra mensaje de error / English: Shows error message
            return
        
        valores = self.tabla.item(self.index,"values")  # Español: Obtiene valores de fila seleccionada / English: Gets values from selected row
        id = valores[0]  # Español: Extrae ID de usuario / English: Extracts user ID
        usuario = valores[1]  # Español: Extrae nombre de usuario / English: Extracts username
        if usuario == self.usuariologin:  # Español: Verifica si usuario intenta eliminarse a sí mismo / English: Checks if user tries to delete themselves
            messagebox.showerror("Error","No te puedes eliminar a ti mismo")  # Español: Muestra mensaje de error / English: Shows error message
        else:  # Español: Si no es autoborrado / English: If not self-deletion
            con = sqlite3.connect("usuarios.db")  # Español: Conecta a base de datos / English: Connects to database
            cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
            cursor.execute("DELETE FROM usuarios WHERE id=?",(id,))  # Español: Elimina usuario de base de datos / English: Deletes user from database
            con.commit()  # Español: Guarda cambios / English: Saves changes
            con.close()  # Español: Cierra conexión / English: Closes connection
            self.actualizartable()  # Español: Actualiza tabla de visualización / English: Updates display table
            self.borrarDatos("Usuario eliminado correctamente")  # Español: Limpia campos y muestra mensaje / English: Clears fields and shows message
        
    def crearusuario(self):  # Español: Método para crear nuevo usuario / English: Method to create new user
        if len(self.usuario.get()) != 0 and len(self.password.get()) != 0:  # Español: Verifica campos no vacíos / English: Checks non-empty fields
            con = sqlite3.connect("usuarios.db")  # Español: Conecta a base de datos / English: Connects to database
            cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
            cursor.execute("INSERT INTO usuarios (usuario,password) VALUES (?,?)",(self.usuario.get(),self.password.get()))  # Español: Inserta nuevo usuario / English: Inserts new user
            con.commit()  # Español: Guarda cambios / English: Saves changes
            con.close()  # Español: Cierra conexión / English: Closes connection
            self.borrarDatos("Usuario agregado correctamente")  # Español: Limpia campos y muestra mensaje / English: Clears fields and shows message
            self.actualizartable()  # Español: Actualiza tabla de visualización / English: Updates display table
        else:  # Español: Si faltan datos / English: If data is missing
            messagebox.showerror("Error","Faltan datos")  # Español: Muestra mensaje de error / English: Shows error message

    def borrarDatos(self,mensaje):  # Español: Limpia campos y muestra mensaje de éxito / English: Clears fields and shows success message
        self.usuario.delete(0,END)  # Español: Limpia campo usuario / English: Clears username field
        self.password.delete(0,END)  # Español: Limpia campo contraseña / English: Clears password field
        messagebox.showinfo("Correcto",mensaje)  # Español: Muestra mensaje informativo / English: Shows informational message

    def actualizartable(self):  # Español: Actualiza la tabla de visualización / English: Updates display table
        for i in self.tabla.get_children():  # Español: Itera sobre todas las filas / English: Iterates over all rows
            self.tabla.delete(i)  # Español: Elimina cada fila / English: Deletes each row
        self.mostrartable()  # Español: Vuelve a cargar datos / English: Reloads data

    def salir(self):  # Español: Método para salir de la aplicación / English: Method to exit application
        self.dos.destroy()  # Español: Cierra ventana de administración / English: Closes management window
        self.ven.destroy()  # Español: Cierra ventana de login (oculta) / English: Closes login window (hidden)
        
    def mostrartable(self):  # Español: Muestra datos de usuarios en tabla / English: Shows user data in table
        con = sqlite3.connect("usuarios.db")  # Español: Conecta a base de datos / English: Connects to database
        cursor = con.cursor()  # Español: Crea cursor para consultas / English: Creates cursor for queries
        cursor.execute("SELECT * FROM usuarios")  # Español: Selecciona todos los usuarios / English: Selects all users
        for i in cursor.fetchall():  # Español: Itera sobre resultados / English: Iterates over results
            self.tabla.insert("",END,values=i)  # Español: Inserta fila en tabla / English: Inserts row into table
        con.close()  # Español: Cierra conexión / English: Closes connection

    def mostrar(self):  # Español: Configura controles de interfaz en ventana / English: Configures interface controls in window
        self.us.config(text=f'Bienvenido \n {self.usuariologin}')  # Español: Actualiza texto de bienvenida / English: Updates welcome text
        Label(self.dos, text="Escribe el usuario").place(x=10,y=10)  # Español: Crea etiqueta para campo usuario / English: Creates label for username field
        self.usuario = Entry(self.dos)  # Español: Crea campo de entrada para usuario / English: Creates entry field for username
        self.usuario.place(x=10,y=30)  # Español: Posiciona campo usuario / English: Positions username field
        Label(self.dos, text="Escribe el password").place(y=10,x=150)  # Español: Crea etiqueta para campo contraseña / English: Creates label for password field
        self.password = Entry(self.dos)  # Español: Crea campo de entrada para contraseña / English: Creates entry field for password
        self.password.place(y=30,x=150)  # Español: Posiciona campo contraseña / English: Positions password field
        columnas = ("ID","USUARIO","PASSWORD")  # Español: Define nombres de columnas para tabla / English: Defines column names for table
        self.tabla = ttk.Treeview(self.dos, columns= columnas, show="headings")  # Español: Crea tabla Treeview / English: Creates Treeview table
        self.tabla.place(x=10, y=100, width=350,height=190)  # Español: Posiciona tabla en ventana / English: Positions table in window
        for col in columnas:   # Español: Itera sobre cada columna / English: Iterates over each column
            self.tabla.heading(col,text=col)   # Español: Establece encabezado de columna / English: Sets column heading
            self.tabla.column(col, anchor="center", width=30)   # Español: Configura propiedades de columna / English: Configures column properties
        scrolly = ttk.Scrollbar(self.dos,orient="vertical", command=self.tabla.yview)   # Español: Crea scrollbar vertical / English: Creates vertical scrollbar
        scrollx = ttk.Scrollbar(self.dos, orient="horizontal", command=self.tabla.xview)   # Español: Crea scrollbar horizontal / English: Creates horizontal scrollbar
        scrolly.place(x=360,y=90,height=200)   # Español: Posiciona scrollbar vertical / English: Positions vertical scrollbar
        scrollx.place(x=10,y=280, width=350)   # Español: Posiciona scrollbar horizontal / English: Positions horizontal scrollbar
        self.tabla.bind("<<TreeviewSelect>>",self.seleccionfila)  # Español: Vincula evento de selección en tabla / English: Binds selection event in table

if __name__=='__main__':  # Español: Punto de entrada principal del programa / English: Main program entry point
    crearBaseDatos()  # Español: Crea base de datos al inicio / English: Creates database at start
    master = Tk()  # Español: Crea ventana principal de tkinter / English: Creates tkinter main window
    app = Principal(master)  # Español: Instancia la aplicación principal / English: Instantiates main application
    app.inicio()  # Español: Inicializa la interfaz de usuario / English: Initializes user interface
    master.mainloop()  # Español: Inicia bucle principal de eventos / English: Starts main event loop
