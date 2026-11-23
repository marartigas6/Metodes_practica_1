import matplotlib.pyplot as plt
import numpy as np
from a_conversions import Valors
from a_definicions import funcio_analitica_en_t, temperatura_en_un_delta_t_euler_explicit

val=Valors()
T_c = val.T_extrem_adim
T_zero = val.T_zero
ene = val.ene
delta_x = val.delta_x_adim
x_0 = val.x_0
alpha = val.alpha
gamma = 0.25
t_a = 0.025
T_t = [T_c]*ene

T_max = (80 + 273.15)/T_zero
T_min = (50 + 273.15)/T_zero

x = np.linspace(0,1,ene)

def trobar_T_min_i_max(T):
    T_int = T[38 : 62]
    T_ext_esq = T[:37]
    T_ext_dre = T[63:]
    if (max(T_int) < T_max) and (min(T_int) > T_min) and (max(T_ext_dre) < T_min) and (max(T_ext_esq) < T_min):
        es_compleix = True
    else:
        es_compleix = False
    return es_compleix

t = 0
while trobar_T_min_i_max(T_t) == False:
    T_t = temperatura_en_un_delta_t_euler_explicit(T_c, T_t, gamma, ene, delta_x)
    t = t + gamma*delta_x**2

t_real = x_0**2*t/alpha

#Dimensionalització de les variables normalitzades i gràfic final de la temperatura en funció de la posició
print('Temperatura al temps òptim')
numerica = [(T*(x_0**2*val.p_ext/val.k) - 273.15) for T in T_t]
analitica = [(f*(x_0**2*val.p_ext/val.k) - 273.15) for f in funcio_analitica_en_t(t,x,T_c)]
plt.plot(x*x_0, numerica, color='black', linestyle='-', label = 'solució numèrica')
plt.plot(x*x_0, analitica, color='pink', linestyle='--', label = 'solució analítica')
plt.axhline(50, color = 'purple', label = 'Temperatura = 50 ºC')
plt.axvline(0.375*x_0, color = 'grey', label = 'canvi de zona')
plt.axvline(0.625*x_0, color = 'grey')
plt.grid(False)
plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
plt.legend(frameon = True)
plt.xlabel('Posició (m)')
plt.ylabel('Temperatura (ºC)')
plt.show()

#Errors per a cada punt x_i (en dimensions reals) respecte la solució analítica
print("Error en funció de la posició")
error_sol = []
for i in range(ene):
    error_sol.append(np.abs(numerica[i]-analitica[i]))

plt.plot(x*val.x_0, error_sol, color = 'black')
plt.grid(False)
plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
plt.ticklabel_format(axis = 'both', style='sci', scilimits=(0, 0))
plt.xlabel('Posició (m)')
plt.ylabel('Error absolut (ºC)')
plt.show()

np.save("temps_optim_adimensional.npy", t)

#Error en el temps que hem de fer servir el làser (delta t en dimensions reals)
delta_t = val.delta_t_adim_bo*x_0**2/alpha

#Solució final
print(f'Hem de fer servir el làser durant {t_real:.2f} \u00b1 {delta_t:.2f} segons.')