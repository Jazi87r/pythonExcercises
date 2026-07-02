# Regresión Lineal Simple con el dataset Diabetes de sklearn

# 1. Importar librerías
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.datasets import load_diabetes

# 2. Cargar el dataset Diabetes
#    Usamos solo la variable BMI (índice de masa corporal) como predictora
diabetes = load_diabetes()
X_full = diabetes.data
y = diabetes.target
feature_names = diabetes.feature_names

# Crear un DataFrame para visualizar fácilmente
df = pd.DataFrame(X_full, columns=feature_names)
# Seleccionar solo la columna 'bmi'
X = df[['bmi']].values

# 3. División en datos de entrenamiento y prueba (80/20)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=0
)

# 4. Entrenar el modelo de regresión lineal
model = LinearRegression()
model.fit(X_train, y_train)
print(f"Modelo entrenado: coeficiente (B1)={model.coef_[0]:.4f}, intercepto (B0)={model.intercept_:.4f}")

# 5. Realizar predicciones
y_pred = model.predict(X_test)

# 6. Calcular métricas de error
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Error cuadrático medio (MSE): {mse:.4f}")
print(f"Coeficiente de determinación (R²): {r2:.4f}")

# 7. Predicción puntual de ejemplo
#    Tomamos un valor de BMI igual a 0.05 (valores están estandarizados)
valor_ejemplo = np.array([[0.05]])
pred_ejemplo = model.predict(valor_ejemplo)[0]
print(f"Predicción de progresión de la enfermedad para BMI=0.05: {pred_ejemplo:.2f}")

# 8. Visualización de resultados
plt.figure(figsize=(8, 5))
# Datos de prueba
plt.scatter(X_test, y_test, label='Datos prueba', marker='x')
# Línea de regresión
tmp = np.linspace(min(X), max(X), 100).reshape(-1, 1)
tmp_pred = model.predict(tmp)
plt.plot(tmp, tmp_pred, color='red', label='Recta de regresión')

plt.xlabel('Índice de Masa Corporal (BMI)')
plt.ylabel('Progresión de la enfermedad')
plt.title('Regresión Lineal Simple con Diabetes')
plt.legend()
plt.grid(True)
plt.show()
