import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
import scipy
print ("ok import")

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
fama['tacana'] = fuzz.trimf(fama.universe, [0, 0, 3])
fama['promedio'] = fuzz.trimf(fama.universe, [2, 5, 8])
fama['generosa'] = fuzz.trimf(fama.universe, [7, 10, 10])

print (" ok configuración")

#visualizar
#diferencia.view()
#catchiness.view()
#fama.view()

for t in diferencia.terms.values():
    print(t.label)

#reglas
rule1 = ctrl.Rule(catchiness['poco'] & diferencia['poco'], fama['tacana'])
rule2 = ctrl.Rule(catchiness['normal'], fama['promedio'])
rule3 = ctrl.Rule(catchiness['mucho'] & diferencia['mucho'], fama['generosa'])
print ("ok reglas")

fama_ctrl = ctrl.ControlSystem([rule1,rule2, rule3])
prop = ctrl.ControlSystemSimulation(fama_ctrl)

for regla in fama_ctrl.rules:
    print (regla.antecedent," --> ",regla.consequent)



valordiferencia=np.double(input("Ingrese el valor de la diferencia: "))
valorcatchiness=np.double(input("Ingrese el valor de catchiness: "))
prop.input['diferencia'] = valordiferencia
prop.input['catchiness'] = valorcatchiness
prop.compute()
resultado=prop.output['fama']
#print(prop.output.keys())
print ("Valor de la salida ",resultado)

fama.view(sim=prop)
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

print (activeRule1)
print (activeRule2)
print (activeRule3)