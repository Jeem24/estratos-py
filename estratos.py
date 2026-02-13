import tkinter as tk
from tkinter import ttk

import matplotlib.pyplot as plt

# Colores fijos por material
MATERIAL_COLORS = {
    "Roca Caliza Dura": "#9A1B05",
    "Roca Caliza Media": "#CE6E2E",
    "Roca Caliza Suave": "#978521",
    "Coquera Vacia": "#251D14",
    "Sascab Granular Humedo": "#7C7B51",
    "Arean Limosa Suave": "#D8D77F",
    "Arcilla": "#CD9918",
}

class PerfilSuelosApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Perfil Estratigráfico")

        self.estratos = []

        self.frame_estratos = tk.Frame(root)
        self.frame_estratos.pack(padx=10, pady=10)

        # Encabezados
        tk.Label(self.frame_estratos, text="Estrato").grid(row=0, column=0)
        tk.Label(self.frame_estratos, text="Material").grid(row=0, column=1)
        tk.Label(self.frame_estratos, text="Espesor (m)").grid(row=0, column=2)

        # Botones
        tk.Button(root, text="Agregar Estrato", command=self.agregar_estrato).pack(pady=5)
        tk.Button(root, text="Generar Perfil", command=self.generar_grafico).pack(pady=5)

        # Agregar primer estrato
        self.agregar_estrato()

    # ------------------------
    def agregar_estrato(self):

        fila = len(self.estratos) + 1

        lbl = tk.Label(self.frame_estratos, text=fila)
        lbl.grid(row=fila, column=0)

        material = ttk.Combobox(self.frame_estratos, values=list(MATERIAL_COLORS.keys()))
        material.current(0)
        material.grid(row=fila, column=1)

        espesor = tk.Entry(self.frame_estratos)
        espesor.insert(0, "1.0")
        espesor.grid(row=fila, column=2)

        btn_eliminar = tk.Button(
            self.frame_estratos,
            text="X",
            command=lambda: self.eliminar_estrato(fila-1)
        )
        btn_eliminar.grid(row=fila, column=3)

        self.estratos.append((lbl, material, espesor, btn_eliminar))

    # ------------------------
    def eliminar_estrato(self, index):

        widgets = self.estratos[index]
        for w in widgets:
            w.destroy()

        self.estratos.pop(index)
        self.reordenar_estratos()

    # ------------------------
    def reordenar_estratos(self):

        for i, (lbl, material, espesor, btn) in enumerate(self.estratos, start=1):
            lbl.config(text=str(i))
            lbl.grid(row=i, column=0)
            material.grid(row=i, column=1)
            espesor.grid(row=i, column=2)
            btn.grid(row=i, column=3)

    # ------------------------
    def generar_grafico(self):

        materiales = []
        espesores = []

        for _, material, espesor, _ in self.estratos:
            try:
                e = float(espesor.get())
                if e > 0:
                    materiales.append(material.get())
                    espesores.append(e)
            except:
                pass

        if not espesores:
            return

        fig, ax = plt.subplots()

        profundidad = 0

        for mat, esp in zip(materiales, espesores):

            ax.bar(
                0,
                esp,
                bottom=profundidad,
                color=MATERIAL_COLORS[mat],
                width=1
            )

            profundidad += esp

        ax.set_ylim(profundidad, 0)
        ax.set_xticks([])
        ax.set_ylabel("Profundidad (m)")
        ax.set_title("Perfil Estratigráfico")

        # Leyenda
        materiales_unicos = list(dict.fromkeys(materiales))
        handles = [
            plt.Rectangle((0,0),1,1,color=MATERIAL_COLORS[m])
            for m in materiales_unicos
        ]
        ax.legend(handles, materiales_unicos)

        plt.show()

if __name__ == "__main__":
    root = tk.Tk()
    app = PerfilSuelosApp(root)
    root.mainloop()

