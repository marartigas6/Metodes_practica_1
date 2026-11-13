import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from conversions import Valors
from euler_explicit import temperatura_en_un_delta_t


val=Valors()
T_c = val.T_extrem_adim
ene = val.ene
delta_x = val.delta_x_adim
gamma = 0.25
t_a = 0.025
T_t = [T_c]*ene
T_zero = val.T_zero
x_zero = val.x_0
x = np.linspace(0,1,ene)


def temperatura_en_molts_T(t_a,T_t, gamma):
    T_per_cada_temps = []
    temps = [0]
    t = 0
    while t < t_a:
        T_t = temperatura_en_un_delta_t(T_t, gamma)
        t = t + gamma*delta_x**2
        T_per_cada_temps.append(T_t.copy())
        temps.append(t)
    return T_per_cada_temps

T_final = np.array(temperatura_en_molts_T(t_a,T_t, gamma))

T_final_real = [T_zero*T-273.15  for T in T_final]
x_real = x*x_zero

figura, ax = plt.subplots()
colors = plt.cm.coolwarm

T_color_fred = 30
T_color_calent = 55

linies_colors = []
for i in range(ene):
    linia = ax.axvline(x_real[i], color = colors(plt.Normalize(vmin = T_color_fred, vmax = T_color_calent)(T_final_real[0][i])), linewidth = 5)
    linies_colors.append(linia)

def actualitzar_linies(i):
    for j, linia in enumerate(linies_colors):
        linia.set_color(colors(plt.Normalize(vmin = T_color_fred, vmax = T_color_calent)(T_final_real[i][j])))
    return linies_colors

ani = FuncAnimation(figura, actualitzar_linies, frames = len(T_final_real), interval = 10, blit = True)
ax.set_xlim(0,x_real[-1])
ax.set_ylim(0,1)
plt.show()
