from tkinter import *  # Español: Importa todos los componentes de tkinter / English: Imports all tkinter components
from tkinter import messagebox  # Español: Importa cuadros de mensaje de tkinter / English: Imports tkinter message boxes


class Principal():  # Español: Clase principal de la aplicación / English: Main application class
    def __init__(self, master):  # Español: Constructor de la clase Principal / English: Constructor of Principal class
        self.ven = master  # Español: Guarda referencia a la ventana principal / English: Stores reference to main window
        self.ven.title('Practica 1 Parcial 3')  # Español: Establece título de la ventana / English: Sets window title
        ancho = 250  # Español: Define ancho de ventana / English: Defines window width
        alto = 200  # Español: Define alto de ventana / English: Defines window height
        ventana_alto = self.ven.winfo_screenwidth()  # Español: Obtiene ancho total de pantalla / English: Gets total screen width
        ventana_ancho = self.ven.winfo_screenheight()  # Español: Obtiene alto total de pantalla / English: Gets total screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Español: Calcula posición horizontal centrada / English: Calculates centered horizontal position
        y = (ventana_ancho // 2) - (alto // 2)  # Español: Calcula posición vertical centrada / English: Calculates centered vertical position
        self.ven.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Español: Configura tamaño y posición de ventana / English: Configures window size and position

    def inicio(self):  # Español: Método para inicializar la interfaz de usuario / English: Method to initialize user interface
        Label(self.ven,text="Escribe un numero").place(x=50,y=20)  # Español: Crea etiqueta para primer número / English: Creates label for first number
        self.n1 = Entry(self.ven)  # Español: Crea campo de entrada para primer número / English: Creates entry field for first number
        self.n1.place(x=50,y=50)  # Español: Posiciona campo del primer número / English: Positions first number field
        Label(self.ven,text="Escribe un numero").place(x=50,y=75)  # Español: Crea etiqueta para segundo número / English: Creates label for second number
        self.n2 = Entry(self.ven)  # Español: Crea campo de entrada para segundo número / English: Creates entry field for second number
        self.n2.place(x=50,y=100)  # Español: Posiciona campo del segundo número / English: Positions second number field
        Button(self.ven,text="Enviar", width=15, command=self.enviar).place(x=50,y=130)  # Español: Botón para enviar números / English: Button to send numbers
        Button(self.ven,text="Salir", width=15, command=self.salir).place(x=50,y=160)  # Español: Botón para salir de la aplicación / English: Button to exit application


        self.ven.mainloop()  # Español: Inicia bucle principal de eventos / English: Starts main event loop

    def enviar(self):  # Español: Método para manejar envío de números / English: Method to handle number submission
        
        try:  # Español: Intenta convertir valores a enteros / English: Attempts to convert values to integers
            n1 = int(self.n1.get())  # Español: Convierte texto del primer campo a entero / English: Converts text from first field to integer
            n2 = int(self.n2.get())  # Español: Convierte texto del segundo campo a entero / English: Converts text from second field to integer
            self.n1.delete(0,END)  # Español: Limpia contenido del primer campo / English: Clears first field content
            self.n2.delete(0,END)  # Español: Limpia contenido del segundo campo / English: Clears second field content
            self.ven.withdraw()  # Español: Oculta ventana principal / English: Hides main window
            otra = Toplevel(self.ven)  # Español: Crea nueva ventana secundaria / English: Creates new secondary window
            Ventanados(otra,self.ven,n1,n2)  # Español: Instancia ventana secundaria con los números / English: Instantiates secondary window with numbers
        except ValueError:  # Español: Captura error si entrada no es numérica / English: Catches error if input is not numeric
            messagebox.showerror("Error","Algun dato no es numero")  # Español: Muestra mensaje de error / English: Shows error message
            self.n1.delete(0,END)  # Español: Limpia campo después del error / English: Clears field after error
            self.n2.delete(0,END)  # Español: Limpia campo después del error / English: Clears field after error

    def salir(self):  # Español: Método para cerrar la aplicación / English: Method to close application
        self.ven.destroy()  # Español: Destruye ventana principal / English: Destroys main window

class Ventanados():  # Español: Clase para ventana secundaria / English: Class for secondary window
    def __init__(self, master, ven, a, b):  # Español: Constructor de Ventanados / English: Ventanados constructor
        self.dos = master  # Español: Guarda referencia a ventana secundaria / English: Stores reference to secondary window
        self.dos.title('Practica 1 Parcial 3')  # Español: Establece título de ventana secundaria / English: Sets secondary window title
        ancho = 250  # Español: Define ancho de ventana secundaria / English: Defines secondary window width
        alto = 200  # Español: Define alto de ventana secundaria / English: Defines secondary window height
        ventana_alto = self.dos.winfo_screenwidth()  # Español: Obtiene ancho de pantalla / English: Gets screen width
        ventana_ancho = self.dos.winfo_screenheight()  # Español: Obtiene alto de pantalla / English: Gets screen height
        x = (ventana_alto // 2) - (ancho // 2)  # Español: Calcula posición X centrada / English: Calculates centered X position
        y = (ventana_ancho // 2) - (alto // 2)  # Español: Calcula posición Y centrada / English: Calculates centered Y position
        self.dos.geometry(f"{ancho}x{alto}+{x}+{y-100}")  # Español: Configura tamaño y posición de ventana / English: Configures window size and position
        Label(self.dos, text="Hola Mundo").place(x=50,y=50)  # Español: Crea etiqueta "Hola Mundo" / English: Creates "Hola Mundo" label
        Button(self.dos, text="Regresar", width=10,command=self.regresar).place(x=50,y=100)  # Español: Botón para regresar a ventana principal / English: Button to return to main window
        self.ven = ven  # Español: Guarda referencia a ventana principal / English: Stores reference to main window
        Button(self.dos, text="Sumar", width=10, command=self.sumar).place(x=50,y=50)  # Español: Botón para sumar números / English: Button to add numbers
        self.n1 = a  # Español: Almacena primer número recibido / English: Stores first received number
        self.n2 = b  # Español: Almacena segundo número recibido / English: Stores second received number
    def sumar(self):  # Español: Método para realizar y mostrar suma / English: Method to perform and show addition
        messagebox.showinfo("La suma",f"La suma de {self.n1} mas {self.n2} es \n {self.n1+self.n2}")  # Español: Muestra resultado de suma en cuadro de mensaje / English: Shows addition result in message box
    def regresar(self):  # Español: Método para regresar a ventana principal / English: Method to return to main window
        self.dos.destroy()  # Español: Cierra ventana secundaria / English: Closes secondary window
        self.ven.deiconify()  # Español: Muestra ventana principal nuevamente / English: Shows main window again

if __name__=='__main__':  # Español: Punto de entrada principal del programa / English: Main program entry point
    master = Tk()  # Español: Crea ventana principal de tkinter / English: Creates tkinter main window
    app = Principal(master)  # Español: Instancia la aplicación principal / English: Instantiates main application
    app.inicio()  # Español: Inicializa la interfaz de usuario / English: Initializes user interface
    master.mainloop()  # Español: Inicia bucle principal de eventos / English: Starts main event loop