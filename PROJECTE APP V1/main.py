# main.py
import tkinter as tk
from app_view import AppView
from app_presenter import AppPresenter
from electrodomestico_model import ElectrodomesticoModel

if __name__ == "__main__":
    # 1. Crear la ventana base de Tkinter
    root = tk.Tk()

    # 2. Inicializar la Vista
    vista = AppView(root)

    # 3. Inicializar el Presentador, conectando Vista y Modelo
    presentador = AppPresenter(vista, ElectrodomesticoModel)

    # 4. Arrancar el bucle principal de la aplicación
    root.mainloop()