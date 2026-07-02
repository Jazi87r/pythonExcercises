import tkinter as tk
from tkinter import filedialog
import numpy as np
from PIL import Image, ImageTk
import random as rd
import threading

def upload_image():
    file_path = filedialog.askopenfilename(filetypes=[("JPEG files", "*.jpg"), ("JPEG files", "*.jpeg"), ("PNG files", "*.png")])
    if not file_path:
        return
    
    original_image = Image.open(file_path).convert("L")
    # Opcional: redimensionar la imagen para reducir tiempo de cómputo
    max_size = (200, 200)
    original_image.thumbnail(max_size, Image.Resampling.LANCZOS)
    
    target = np.array(original_image)
    
    # Ejecutar la evolución en un hilo aparte
    threading.Thread(target=run_evolution, args=(target,)).start()

def run_evolution(target):
    print("Inicio del proceso evolutivo...")
    best_individual, best_fitness = evolve_best_individual(target)
    print("Proceso finalizado. Mejor fitness:", best_fitness)
    # Convertir el resultado a imagen y actualizar la GUI en el hilo principal
    def update_image():
        result_image = Image.fromarray(np.clip(best_individual, 0, 255).astype(np.uint8))
        img_display = ImageTk.PhotoImage(result_image)
        label_result.config(image=img_display)
        label_result.image = img_display
    root.after(0, update_image)

def get_individual(shape):
    return np.random.randint(0, 256, shape, dtype=np.uint8)

def fitness(individual, target):
    # Usamos el error absoluto medio negativo (menor error = mayor fitness)
    return -np.mean(np.abs(individual - target))

def tournament_selection(population, target, tournament_size=3):
    selected = []
    for _ in range(len(population)):
        contenders = [rd.choice(population) for _ in range(tournament_size)]
        best = max(contenders, key=lambda ind: fitness(ind, target))
        selected.append(best)
    return selected

def crossover(parent1, parent2):
    # Cruce per-pixel: para cada píxel, se decide aleatoriamente de qué padre copiar el valor
    mask = np.random.rand(*parent1.shape) < 0.5
    child = np.where(mask, parent1, parent2)
    return child

def mutate(individual, mutation_rate=0.01, mutation_strength=20):
    # Mutación aditiva: se añade un pequeño ruido a los píxeles seleccionados
    mutation_mask = np.random.rand(*individual.shape) < mutation_rate
    noise = np.random.randint(-mutation_strength, mutation_strength + 1, individual.shape)
    individual = individual.astype(int)
    individual[mutation_mask] += noise[mutation_mask]
    individual = np.clip(individual, 0, 255).astype(np.uint8)
    return individual

def evolve_best_individual(target, population_size=20, generations=50):
    """
    Para pruebas, se han reducido el tamaño de población y generaciones.
    Aumenta estos valores cuando estés seguro de que el código funciona.
    """
    shape = target.shape
    population = [get_individual(shape) for _ in range(population_size)]
    best_individual = None
    best_fitness = float('-inf')
    elite_size = 2

    for gen in range(generations):
        fitness_scores = [fitness(ind, target) for ind in population]
        max_idx = np.argmax(fitness_scores)
        if fitness_scores[max_idx] > best_fitness:
            best_fitness = fitness_scores[max_idx]
            best_individual = population[max_idx].copy()
        if gen % 10 == 0:
            print(f"Generación {gen}: mejor fitness = {best_fitness}")

        elite_indices = np.argsort(fitness_scores)[-elite_size:]
        elites = [population[i] for i in elite_indices]

        selected = tournament_selection(population, target)
        new_population = []
        for _ in range(population_size - elite_size):
            parent1 = selected[rd.randint(0, len(selected) - 1)]
            parent2 = selected[rd.randint(0, len(selected) - 1)]
            child = crossover(parent1, parent2)
            child = mutate(child)
            new_population.append(child)

        population = elites + new_population

    return best_individual, best_fitness

# Configuración de la interfaz gráfica
root = tk.Tk()
root.title("Optimización de Imágenes con Algoritmo Genético")

btn_upload = tk.Button(root, text="Cargar Imagen", command=upload_image)
btn_upload.pack()

label_result = tk.Label(root)
label_result.pack()

root.mainloop()