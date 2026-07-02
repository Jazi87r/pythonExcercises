import tkinter as tk
from tkinter import messagebox
import random
from collections import deque

CELL_SIZE = 80

# Crear mundo (oculto al agente)
def crear_mundo():
    mundo = [['' for _ in range(4)] for _ in range(4)]
    posiciones_validas = [(x, y) for x in range(4) for y in range(4) if (x, y) != (0, 0)]

    x_w, y_w = random.choice(posiciones_validas)
    mundo[x_w][y_w] += 'W'
    posiciones_validas.remove((x_w, y_w))

    for _ in range(3):
        if not posiciones_validas:
            break
        x_p, y_p = random.choice(posiciones_validas)
        mundo[x_p][y_p] += 'P'
        posiciones_validas.remove((x_p, y_p))

    x_o, y_o = random.choice(posiciones_validas)
    mundo[x_o][y_o] += 'O'

    for x in range(4):
        for y in range(4):
            if 'P' in mundo[x][y]:
                for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 4 and 0 <= ny < 4 and 'B' not in mundo[nx][ny]:
                        mundo[nx][ny] += 'B'
            if 'W' in mundo[x][y]:
                for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < 4 and 0 <= ny < 4 and 'H' not in mundo[nx][ny]:
                        mundo[nx][ny] += 'H'

    return mundo

def mostrar_mundo(mundo):
    print("\n🌍 Mundo (solo visible para el usuario):")
    for fila in mundo:
        print(' | '.join(cell if cell else ' ' for cell in fila))
    print()

class Agente:
    def __init__(self):
        self.x = 0
        self.y = 0
        self.memoria = {}
        self.visitadas = set()
        self.sospechosas = set()
        self.frontera = deque([(0, 0)])
        self.oro_encontrado = False
        self.vivo = True

    def actualizar_memoria(self, percepciones):
        pos = (self.x, self.y)
        self.memoria[pos] = percepciones
        self.visitadas.add(pos)

        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = self.x + dx, self.y + dy
            vecino = (nx, ny)
            if 0 <= nx < 4 and 0 <= ny < 4:
                if vecino not in self.visitadas and vecino not in self.frontera:
                    self.frontera.append(vecino)

        if 'brisa' in percepciones or 'hedor' in percepciones:
            for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
                nx, ny = self.x + dx, self.y + dy
                if 0 <= nx < 4 and 0 <= ny < 4:
                    vecino = (nx, ny)
                    if vecino not in self.visitadas:
                        self.sospechosas.add(vecino)

    def decidir_movimiento(self):
        while self.frontera:
            objetivo = self.frontera.popleft()
            if objetivo not in self.sospechosas:
                return objetivo

        for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
            nx, ny = self.x + dx, self.y + dy
            if 0 <= nx < 4 and 0 <= ny < 4:
                return (nx, ny)

        return (self.x, self.y)

class JuegoApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Juego del Mundo Wumpus")
        self.canvas = tk.Canvas(master, width=4*CELL_SIZE, height=4*CELL_SIZE)
        self.canvas.pack()
        self.btn_jugar = tk.Button(master, text="Jugar", command=self.jugar)
        self.btn_jugar.pack(pady=10)
        self.mundo = None
        self.agente = None
        self.pasos = 0

    def dibujar_mundo(self):
        self.canvas.delete("all")
        for i in range(4):
            for j in range(4):
                x1 = j * CELL_SIZE
                y1 = i * CELL_SIZE
                x2 = x1 + CELL_SIZE
                y2 = y1 + CELL_SIZE
                self.canvas.create_rectangle(x1, y1, x2, y2, fill="white")
                contenido = self.mundo[i][j]
                if contenido:
                    self.canvas.create_text((x1 + x2) // 2, (y1 + y2) // 2, text=contenido, font=("Arial", 12))

        ax, ay = self.agente.x, self.agente.y
        x1 = ay * CELL_SIZE
        y1 = ax * CELL_SIZE
        x2 = x1 + CELL_SIZE
        y2 = y1 + CELL_SIZE
        self.canvas.create_oval(x1+10, y1+10, x2-10, y2-10, fill="blue")

    def jugar(self):
        self.mundo = crear_mundo()
        mostrar_mundo(self.mundo)
        self.agente = Agente()
        self.pasos = 0
        self.ejecutar_paso()

    def ejecutar_paso(self):
        if self.pasos >= 50 or not self.agente.vivo or self.agente.oro_encontrado:
            if self.pasos >= 50:
                print("⏳ El agente ha agotado el número de pasos sin encontrar el oro.")
            return

        x, y = self.agente.x, self.agente.y
        celda = self.mundo[x][y]
        percepciones = []
        if 'B' in celda: percepciones.append('brisa')
        if 'H' in celda: percepciones.append('hedor')
        if 'O' in celda: percepciones.append('brillo')

        print(f"Paso {self.pasos + 1}: Agente en ({x}, {y}), percepciones: {percepciones}")
        self.agente.actualizar_memoria(percepciones)
        self.dibujar_mundo()

        if 'P' in celda or 'W' in celda:
            print("💀 El agente ha muerto.")
            messagebox.showinfo("Resultado", "💀 El agente ha muerto.")
            self.agente.vivo = False
            return

        if 'O' in celda:
            print("🏆 El agente ha encontrado el oro. ¡Victoria!")
            messagebox.showinfo("Resultado", "🏆 El agente ha encontrado el oro. ¡Victoria!")
            self.agente.oro_encontrado = True
            return

        nueva_x, nueva_y = self.agente.decidir_movimiento()
        self.agente.x, self.agente.y = nueva_x, nueva_y
        self.pasos += 1
        self.master.after(600, self.ejecutar_paso)

if __name__ == "__main__":
    root = tk.Tk()
    app = JuegoApp(root)
    root.mainloop()
