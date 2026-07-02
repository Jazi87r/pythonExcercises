import tkinter as tk
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
import scipy
def calculate_fame(catchiness1, diferencia1):
    # variables
    catchiness = ctrl.Antecedent(np.arange(0, 10, 0.5), 'catchiness')
    diferencia = ctrl.Antecedent(np.arange(0, 10, 0.5), 'diferencia')
    fama = ctrl.Consequent(np.arange(0, 10, 0.5), 'fama')
    print ("Ok variables")
    
    #configurar Membership Function -- diferencia
    diferencia['poco']=fuzz.trapmf(diferencia.universe,[0,0,1.5,3])
    diferencia['normal']=fuzz.trapmf(diferencia.universe,[2.5,4,7,7.5])
    diferencia['mucho']=fuzz.trapmf(diferencia.universe,[7,9,10,10])

    #configurar MF -- catchiness
    catchiness['poco']=fuzz.trapmf(catchiness.universe,[0,0,4,5])
    catchiness['normal']=fuzz.trapmf(catchiness.universe,[4,6,7,8])
    catchiness['mucho']=fuzz.trapmf(catchiness.universe,[7,9,10,10])

    #configurar MF -- fama
    fama['underground'] = fuzz.trimf(fama.universe, [0, 0, 3])
    fama['indie'] = fuzz.trimf(fama.universe, [2, 5, 8])
    fama['mainstream'] = fuzz.trimf(fama.universe, [7, 10, 10])

    print (" ok configuración")

    #visualizar
    #diferencia.view()
    #catchiness.view()
    #fama.view()

    for t in diferencia.terms.values():
        print(t.label)

    #reglas
    rule1 = ctrl.Rule(catchiness['poco'] & diferencia['poco'], fama['underground'])
    rule2 = ctrl.Rule(catchiness['normal'], fama['indie'])
    rule3 = ctrl.Rule(catchiness['mucho'] & diferencia['mucho'], fama['mainstream'])
    print ("ok reglas")

    fama_ctrl = ctrl.ControlSystem([rule1,rule2, rule3])
    prop = ctrl.ControlSystemSimulation(fama_ctrl)

    for regla in fama_ctrl.rules:
        print (regla.antecedent," --> ",regla.consequent)



    valordiferencia=np.double(catchiness1)
    valorcatchiness=np.double(diferencia1)
    prop.input['diferencia'] = valordiferencia
    prop.input['catchiness'] = valorcatchiness
    prop.compute()
    resultado=prop.output['fama']
    #print(prop.output.keys())
    print ("Valor de la salida ",resultado)

    #fama.view(sim=prop)
    plt.show()

    diferenciapoco = fuzz.interp_membership(diferencia.universe, diferencia['poco'].mf, valordiferencia)
    diferencianormal = fuzz.interp_membership(diferencia.universe, diferencia['normal'].mf, valordiferencia)
    diferenciamucho = fuzz.interp_membership(diferencia.universe, diferencia['mucho'].mf, valordiferencia)
    print (diferenciapoco, diferencianormal, diferenciamucho)

    catchinesspoco = fuzz.interp_membership(catchiness.universe, catchiness['poco'].mf, valorcatchiness)
    catchinessNormal = fuzz.interp_membership(catchiness.universe, catchiness['normal'].mf, valorcatchiness)
    catchinessmucho = fuzz.interp_membership(catchiness.universe, catchiness['mucho'].mf, valorcatchiness)
    print (catchinesspoco, catchinessNormal, catchinessmucho)

    activeRule1 = np.fmin(diferenciapoco, catchinesspoco)
    activeRule2 = np.fmax(diferencianormal, 0)
    activeRule3 = np.fmin(diferenciamucho, catchinessmucho)

    print ("isaias43")
    print (activeRule1)
    print (activeRule2)
    print (activeRule3)

    if activeRule1 > activeRule2 and activeRule1 > activeRule3:
        fame_result="underground"
    elif activeRule2 > activeRule1 and activeRule2 > activeRule3:
        fame_result="independiente"
    elif activeRule3 > activeRule1 and activeRule3 > activeRule2:
        fame_result="mainstream"

    
    
    return fame_result

def estimate_fame():
    try:
        # Replace commas with dots to handle different locale settings
        catchiness = float(catchiness_entry.get().replace(",", "."))
        diferencia = float(diferencia_entry.get().replace(",", "."))

        # Call the fame calculation function
        fame_result = calculate_fame(catchiness, diferencia)

        # Update the result label
        result_label.config(text=f"La fama de la canción será: {fame_result}")
    
    except ValueError:
        result_label.config(text="Error: Ingrese valores numéricos")


# Create main window
root = tk.Tk()
root.title("Estimador de fama de una canción")
root.geometry("400x250")

# Catchiness input
tk.Label(root, text="Catchiness:").pack(pady=5)
catchiness_entry = tk.Entry(root)
catchiness_entry.pack()

# Diferencia input
tk.Label(root, text="Diferencia:").pack(pady=5)
diferencia_entry = tk.Entry(root)
diferencia_entry.pack()

# Calculate button
calculate_button = tk.Button(root, text="Calcular fama", command=estimate_fame)
calculate_button.pack(pady=10)
#calculate_button.bind("<Return>",estimate_fame)

# Output label
result_label = tk.Label(root, text="ingrese los datos", font=("Arial", 12))
result_label.pack(pady=10)

# Run GUI
root.mainloop()
