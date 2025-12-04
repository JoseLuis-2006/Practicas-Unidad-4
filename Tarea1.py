from tkinter import *  # Español: Importa todos los elementos de tkinter / English: Imports all elements from tkinter
from tkinter import messagebox  # Español: Importa el módulo de cuadros de mensaje / English: Imports the messagebox module
from tkinter import ttk  # Español: Importa widgets temáticos de tkinter / English: Imports themed tkinter widgets
import tkinter as tk  # Español: Importa tkinter con alias 'tk' / English: Imports tkinter with alias 'tk'


class Principal():
    def __init__(self, master):  # Español: Constructor de la clase Principal / English: Constructor of Principal class
        self.ven = master  # Español: Asigna ventana principal al atributo / English: Assigns main window to attribute
        self.ven.title('Tarea 1 Parcial 3')  # Español: Establece título de ventana / English: Sets window title
        ancho = 250  # Español: Define ancho de ventana / English: Defines window width
        alto = 200  # Español: Define alto de ventana / English: Defines window height
        ventana_alto = self.ven.winfo_screenwidth()  # Español: Obtiene ancho total de pantalla / English: Gets total screen width
        ventana_ancho = self.ven.winfo_screenheight()  # Español: Obtiene alto total de pantalla / English: Gets total screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Español: Calcula posición horizontal centrada / English: Calculates centered horizontal position
        y = (ventana_ancho // 2) - (alto // 2)  # Español: Calcula posición vertical centrada / English: Calculates centered vertical position
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Español: Configura geometría y posición de ventana / English: Configures window geometry and position

    def inicio(self):  # Español: Método para inicializar interfaz / English: Method to initialize interface
        self.entr = Entry(self.ven) #Entry
        self.entr.place(x=70,y=50)  # Español: Coloca campo de entrada en coordenadas / English: Places entry field at coordinates
        Button(self.ven, text="Enviar",command=self.enviar,width=9).place(x=100,y=80) #Button

    def enviar(self):  # Español: Método para manejar envío de datos / English: Method to handle data submission
        if self.entr.get() == "":  # Español: Verifica si campo está vacío / English: Checks if field is empty
            messagebox.showerror("Error","Ingresa algun numero")  # Español: Muestra error si está vacío / English: Shows error if empty
        else:  # Español: Si hay contenido en el campo / English: If field has content
            try:  # Español: Intenta convertir a número entero / English: Attempts to convert to integer
                num = int(self.entr.get())  # Español: Convierte texto a número entero / English: Converts text to integer
                self.entr.delete(0,END)  # Español: Limpia contenido del campo / English: Clears field content
                self.ven.withdraw()  # Español: Oculta ventana principal / English: Hides main window
                otra = Toplevel(self.ven)  # Español: Crea nueva ventana secundaria / English: Creates new secondary window
                Ventanados(otra,self.ven,num)  # Español: Instancia ventana secundaria / English: Instantiates secondary window
            except ValueError:  # Español: Captura error de conversión numérica / English: Catches numeric conversion error
                messagebox.showerror("Error","Solo se permiten numeros")  # Español: Muestra error de valor no numérico / English: Shows non-numeric value error
                self.entr.delete(0,END)  # Español: Limpia campo después del error / English: Clears field after error

class Ventanados():
    def __init__(self,master,ven,num):  # Español: Constructor de Ventanados / English: Ventanados constructor
        self.ven = ven  # Español: Guarda referencia a ventana principal / English: Stores reference to main window
        self.ven2 = master  # Español: Asigna ventana secundaria al atributo / English: Assigns secondary window to attribute
        self.ven2.title('Tarea 1 Parcial 3')  # Español: Establece título de ventana secundaria / English: Sets secondary window title
        ancho = 150  # Español: Ancho para ventana secundaria / English: Width for secondary window
        alto = 300  # Español: Alto para ventana secundaria / English: Height for secondary window
        ventana_alto = self.ven2.winfo_screenwidth()  # Español: Obtiene ancho de pantalla actual / English: Gets current screen width
        ventana_ancho = self.ven2.winfo_screenheight()  # Español: Obtiene alto de pantalla actual / English: Gets current screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Español: Calcula posición X centrada / English: Calculates centered X position
        y = (ventana_ancho // 2) - (alto // 2)  # Español: Calcula posición Y centrada / English: Calculates centered Y position
        self.ven2.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Español: Configura geometría de ventana secundaria / English: Configures secondary window geometry

        Button(self.ven2,text="Regresar",command=self.regresar,width=10).place(x=40,y=240)  # Español: Crea y coloca botón de regreso / English: Creates and places return button

        columnas = ("Numeros")  # Español: Define nombre de columna para Treeview / English: Defines column name for Treeview
        self.listview = ttk.Treeview(self.ven2,columns=columnas,show="headings")  # Español: Crea widget Treeview / English: Creates Treeview widget
        self.listview.place(x=10, y=10, width=127,height=190)  # Español: Posiciona Treeview en ventana / English: Positions Treeview in window
        self.listview.heading(0,text=columnas)   # Español: Establece encabezado de columna / English: Sets column heading
        self.listview.column(0, anchor="center", width=30)  # Español: Configura alineación y ancho de columna / English: Configures column alignment and width

        scrolly = ttk.Scrollbar(self.ven2,orient="vertical", command=self.listview.yview)   # Español: Crea barra de desplazamiento vertical / English: Creates vertical scrollbar
        scrolly.place(x=135,y=10,height=190)   # Español: Posiciona barra de desplazamiento / English: Positions scrollbar

        for i in range(0,num):  # Español: Itera según el número ingresado / English: Iterates based on entered number
            self.listview.insert("",END,values=num)  # Español: Inserta valores en Treeview (tiene error) / English: Inserts values into Treeview (has error)

    def regresar(self):  # Español: Método para regresar a ventana principal / English: Method to return to main window
        self.ven2.destroy()  # Español: Cierra ventana secundaria / English: Closes secondary window
        self.ven.deiconify()  # Español: Muestra ventana principal nuevamente / English: Shows main window again


if __name__=='__main__':  # Español: Punto de entrada del programa / English: Program entry point
    master = Tk()  # Español: Crea ventana raíz de tkinter / English: Creates tkinter root window
    app = Principal(master)  # Español: Instancia la aplicación principal / English: Instantiates main application
    app.inicio()  # Español: Inicializa la interfaz de usuario / English: Initializes user interface
    master.mainloop()  # Español: Inicia bucle principal de la aplicación / English: Starts application main loop