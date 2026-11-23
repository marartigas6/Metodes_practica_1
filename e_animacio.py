import numpy as np
import matplotlib.pyplot as plt
from matplotlib.cm import ScalarMappable
from matplotlib.animation import FuncAnimation
from a_conversions import Valors
from a_definicions import temperatura_en_un_delta_t_euler_explicit


val=Valors()
T_c = val.T_extrem_adim
ene = val.ene
delta_x = val.delta_x_adim
gamma = 0.25
t_sol = np.load('temps_optim_adimensional.npy')
T_t = [T_c]*ene
T_zero = val.T_zero
x_0 = val.x_0
x = np.linspace(0,1,ene)


def temperatura_en_molts_T(t_sol,T_t, gamma):
    T_per_cada_temps = []
    temps = [0]
    t = 0
    while t < t_sol:
        T_t = temperatura_en_un_delta_t_euler_explicit(T_c, T_t, gamma, ene, delta_x)
        t = t + gamma*delta_x**2
        T_per_cada_temps.append(T_t.copy())
        temps.append(t)
    return T_per_cada_temps

T_final = np.array(temperatura_en_molts_T(t_sol,T_t, gamma))

T_final_real = [T_zero*T-273.15  for T in T_final]
x_real = x*x_0

figura, ax = plt.subplots()
colors = plt.cm.hot_r

T_color_fred = 35
T_color_calent = 55

linies_colors = []
for i in range(ene):
    linia = ax.axvline(x_real[i], color = colors(plt.Normalize(vmin = T_color_fred, vmax = T_color_calent)(T_final_real[0][i])), linewidth = 5)
    linies_colors.append(linia)

linia1 = ax.axvline(0.375*x_0, color='grey', linewidth=2, label = 'canvi de zona')
linia2 = ax.axvline(0.635*x_0, color='grey', linewidth=2)
llegenda = ax.legend(handles=[linia1], loc='upper right', framealpha=1)
llegenda.set_zorder(10)

sm = ScalarMappable(cmap=colors, norm=plt.Normalize(vmin=T_color_fred, vmax=T_color_calent))
figura.colorbar(sm, ax=ax, label='Temperatura (°C)')
def actualitzar_linies(i):
    for j, linia in enumerate(linies_colors):
        linia.set_color(colors(plt.Normalize(vmin = T_color_fred, vmax = T_color_calent)(T_final_real[i][j])))
    return linies_colors + [linia1, linia2, llegenda]

ani = FuncAnimation(figura, actualitzar_linies, frames = len(T_final_real), interval = 1, blit = True)

ax.set_xlim(0,x_real[-1])
ax.set_ylim(0,1)
plt.show()
