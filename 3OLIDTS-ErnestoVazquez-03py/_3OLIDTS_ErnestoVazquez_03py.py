import tkinter as tk
from tkinter import messagebox
def calcular_temps():
    if(tbCelsius.get() or tbFarenheit.get() or tbKelvin.get()):
        try:
            print("Calculando temperatura")
            if(tbCelsius.get()):
                print("Calculando desde Celsius")
                ce=float(tbCelsius.get())
                fa=(ce*9/5)+32
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
                ke = ce +273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
            elif(tbFarenheit.get()):
                print("Calculando desde Farenheit")
                fa=float(tbFarenheit.get())
                ce = (fa-32)*5/9
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str(round(ce, 2)))
                ke = ce+273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(ke, 2)))
            elif (tbKelvin):
                print("Calculando desde Kelvin")
                ke= float(tbKelvin.get())
                ce= ke-273.15
                tbCelsius.delete(0, tk.END)
                tbCelsius.insert(0, str(round(ce, 2)))
                fa= (ce*9/5) + 32
                tbFarenheit.delete(0, tk.END)
                tbFarenheit.insert(0, str(round(fa, 2)))
        except ValueError:
            messagebox.showerror(title = "Error", message = "Tipo de dato ingresado incompatible")
    else:
        messagebox.showwarning(title= "Advertencia", message = "Los contenedores estan vacios")
def limpiar():
    #print("Limpiando")
    #messagebox.showinfo("Limpiando", "Se estan borrando los valores")
    tbCelsius.delete(0, tk.END)
    tbFarenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo(title = "Limpiando", message = "Se estan borrando los valores")
#crear ventana principal
ventana = tk.Tk()
ventana.title("Conversor basico de temperaturas")
#etiquetas
#tk.Label(ventana, text = "Celsius").grid(row=0, column = 0, padx = 10, pady = 10)
lbCelsius = tk.Label(ventana, text = "Celsius")
lbCelsius.grid(row = 0, column = 0, padx = 10, pady = 10)
#tk.Label(ventana, text = "Farenheit").grid(row=1, column = 0, padx = 10, pady = 10)
lbFarenheit = tk.Label(ventana, text="Farenheit")
lbFarenheit.grid(row=1, column = 0, padx = 10, pady = 10)
#tk.Label(ventana, text = "Kelvin").grid(row=2, column = 0, padx = 10, pady = 10)
lbKelvin = tk.Label(ventana, text="Kelvin")
lbKelvin.grid(row=2, column = 0, padx = 10, pady = 10)

#entradas
tbCelsius = tk.Entry(ventana)
tbFarenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)
tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFarenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)
#botones
btnCalcular=tk.Button(ventana, text= "Calcular", command = calcular_temps)
btnLimpiar=tk.Button(ventana, text="Limpiar", command=limpiar)
btnCalcular.grid(row = 3, column = 0, columnspan = 2, pady = 10)
btnLimpiar.grid(row = 4, column = 0, padx = 10, pady = 10)
btnSalir=tk.Button(ventana, text = "Salir", command = ventana.quit)
btnSalir.grid(row = 4, column = 1, padx = 10, pady = 10)
#ejecucion de la ventana
ventana.mainloop()