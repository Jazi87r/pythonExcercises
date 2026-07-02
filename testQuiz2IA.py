import tkinter as tk
from tkinter import filedialog
import numpy as np 
from PIL import Image, ImageTk 
import random as rd 
import threading 

# Función para cargar una imagen y procesarla
def upload_image():
    file_path = filedialog.askopenfilename(filetypes=[("JPEG files", "*.jpg"), ("JPEG files", "*.jpeg"), ("PNG files", "*.png")])
    if not file_path:
        return  # Si no se selecciona un archivo, salir
    
    # Cargar la imagen en escala de grises y reducir su tamaño
    original_image = Image.open(file_path).convert("L")  # Convertimos a escala de grises
    max_size = (200, 200)
    original_image.thumbnail(max_size, Image.Resampling.LANCZOS)
    
    target = np.array(original_image)  # Convertimos la imagen en un array NumPy
    
    # Ejecutar el proceso de evolución en un hilo separado
    threading.Thread(target=run_evolution, args=(target,)).start()

# Función para iniciar el algoritmo genético
def run_evolution(target):
    print("Inicio del proceso evolutivo...")
    best_individual, best_fitness = evolve_best_individual(target)
    print("Proceso finalizado. Mejor fitness:", best_fitness)
    
    # Función para actualizar la imagen en la GUI
    def update_image():
        result_image = Image.fromarray(np.clip(best_individual, 0, 255).astype(np.uint8))
        img_display = ImageTk.PhotoImage(result_image)
        label_result.config(image=img_display)
        label_result.image = img_display
    
    root.after(0, update_image)  # Actualiza la imagen en la interfaz gráfica

# Genera una imagen aleatoria
def get_individual(shape):
    return np.random.randint(0, 256, shape, dtype=np.uint8)

# Función de evaluación (fitness): calcula la similitud con la imagen objetivo
def fitness(individual, target):
    return -np.mean((individual - target) ** 2) 

# Selección por torneo: elige los mejores individuos
def tournament_selection(population, target, tournament_size=3):
    selected = []
    for _ in range(len(population)):
        contenders = [rd.choice(population) for _ in range(tournament_size)]
        best = max(contenders, key=lambda ind: fitness(ind, target))
        selected.append(best)
    return selected

# Cruce por bloques: intercambia regiones entre dos padres
def block_crossover(parent1, parent2, block_size=20):
    child = parent1.copy()
    h, w = parent1.shape
    for i in range(0, h, block_size):
        for j in range(0, w, block_size):
            if rd.random() < 0.5:
                child[i:i+block_size, j:j+block_size] = parent2[i:i+block_size, j:j+block_size]
    return child

# Mutación: modifica ciertos píxeles de manera aleatoria
def mutate(individual, mutation_rate, mutation_strength):
    mutation_mask = np.random.rand(*individual.shape) < mutation_rate
    noise = np.random.randint(-mutation_strength, mutation_strength + 1, individual.shape)
    individual = individual.astype(int)
    individual[mutation_mask] += noise[mutation_mask]
    individual = np.clip(individual, 0, 255).astype(np.uint8)  # Asegurar valores válidos
    return individual

# Algoritmo genético
def evolve_best_individual(target, population_size=50, generations=500):
    shape = target.shape
    population = [get_individual(shape) for _ in range(population_size)]  # Generar población inicial
    best_individual = None
    best_fitness = float('-inf')
    elite_size = 2  # Número de mejores individuos preservados
    initial_mutation_rate = 0.05  # Probabilidad inicial de mutación
    initial_mutation_strength = 30  # Intensidad de la mutación
    
    for gen in range(generations):
        fitness_scores = [fitness(ind, target) for ind in population]
        max_idx = np.argmax(fitness_scores)
        if fitness_scores[max_idx] > best_fitness:
            best_fitness = fitness_scores[max_idx]
            best_individual = population[max_idx].copy()
        
        if gen % 10 == 0:
            print(f"Generación {gen}: mejor fitness = {best_fitness}")
        
        # Disminuir la mutación progresivamente
        mutation_rate = initial_mutation_rate * (1 - gen / generations)
        mutation_strength = int(initial_mutation_strength * (1 - gen / generations)) + 1
        
        # Mantener la élite (los mejores individuos)
        elite_indices = np.argsort(fitness_scores)[-elite_size:]
        elites = [population[i] for i in elite_indices]
        
        selected = tournament_selection(population, target)
        new_population = []
        for _ in range(population_size - elite_size):
            parent1 = selected[rd.randint(0, len(selected) - 1)]
            parent2 = selected[rd.randint(0, len(selected) - 1)]
            child = block_crossover(parent1, parent2, block_size=20)
            child = mutate(child, mutation_rate, mutation_strength)
            new_population.append(child)
        
        population = elites + new_population  # Reemplazar la población
    
    return best_individual, best_fitness  # Devolver el mejor individuo encontrado

# Configuración de la interfaz gráfica
root = tk.Tk()
root.title("Optimización de Imágenes con Algoritmo Genético")

btn_upload = tk.Button(root, text="Cargar Imagen", command=upload_image)
btn_upload.pack()

label_result = tk.Label(root)
label_result.pack()

root.mainloop()