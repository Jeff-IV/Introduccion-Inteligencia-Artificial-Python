import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt

# FUNCION TRIANGULAR
x = np.linspace(0, 40, 1000) #creamos un arreglo con 1000 números (igualmente espaciados) entre 0 y 40 
mf_triangular = fuzz.trimf(x, [10, 20, 30]) #donde empieza a crecer, punto máximo y donde termina de decrecer

plt.figure()
plt.plot(x, mf_triangular, 'b', linewidth=1.5, label='Triangular')
plt.title('Función de Pertenencia Triangular')
plt.xlabel('Temperatura')
plt.ylabel('Grado de pertenencia')
plt.legend()
plt.show()

# FUNCION TRAPEZOIDAL
mf_trapezoidal = fuzz.trapmf(x, [10, 15, 25, 30]) #donde inicia a crecer, donde empieza la planicie, donde termina la planicie, donde termina de decrecer

plt.figure()
plt.plot(x, mf_trapezoidal, 'r', linewidth=1.5, label='Trapezoidal')
plt.title('Función de Pertenencia Trapezoidal')
plt.xlabel('Temperatura')
plt.ylabel('Grado de pertenencia')
plt.legend()
plt.show()

# FUNCION GAUSSIANA 
mf_gaussiana = fuzz.gaussmf(x, 20, 5) #su centro y su desviación estándar

plt.figure()
plt.plot(x, mf_gaussiana, 'g', linewidth=1.5, label='Gaussiana')
plt.title('Función de Pertenencia Gaussiana')
plt.xlabel('Temperatura')
plt.ylabel('Grado de pertenencia')
plt.legend()
plt.show()

# FUNCION SIGMOIDAL
mf_sigmoidal = fuzz.sigmf(x, 20, 1) #centro de la curva y su pendiente

plt.figure()
plt.plot(x, mf_sigmoidal, 'k', linewidth=1.5, label='Sigmoidal')
plt.title('Función de Pertenencia Sigmoidal')
plt.xlabel('Temperatura')
plt.ylabel('Grado de pertenencia')
plt.legend()
plt.show()

#FUNCION BELL
x = np.linspace(-10, 10, 100)

# Parámetros para la función Bell
a = 2 #su ancho
b = 3#su pendiente
c = 0#centro de la curva

y = fuzz.gbellmf(x, a, b, c) 

# Graficar
plt.figure()
plt.plot(x, y, 'b', linewidth=1.5, label='Bell')
plt.title('Función de Pertenencia Bell')
plt.legend()
plt.show()

# FUNCIÓN S
# Parámetros para la función S son los puntos de inflexión de la curva
a = 0 
c = 5

# Generar los valores de membresía
y = fuzz.smf(x, a, c)

# Graficar
plt.figure()
plt.plot(x, y, 'g', linewidth=1.5, label='S')
plt.title('Función de Pertenencia S')
plt.legend()
plt.show()

# FUNCIÓN Z O COMPLEMENTO DE S
# Parámetros para la función Z son los puntos de inflexión de la curva
a = -5
c = 0

# Generar los valores de membresía
y = fuzz.zmf(x, a, c)

# Graficar
plt.figure()
plt.plot(x, y, 'r', linewidth=1.5, label='Z')
plt.title('Función de Pertenencia Z')
plt.legend()
plt.show()