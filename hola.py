import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from conversions import Valors
from funcio_analitica import funcio_analitica_en_t
from euler_explicit import temperatura_en_un_delta_t


val=Valors()
T_c = val.T_extrem_adim
ene = val.ene
delta_x = val.delta_x_adim
gamma = 0.25
t_a = 0.025
T_t = [T_c]*ene
T_zero = val.T_zero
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

T_final = temperatura_en_molts_T(t_a,T_t, gamma)

figura, ax = plt.subplots()
colors = plt.cm.coolwarm

T_color_fred = (30 + 273.15)/T_zero
T_color_calent = (85 + 273.15)/T_zero

sc = ax.scatter(x, T_final[0], c=T_final[0], cmap = colors, norm = plt.Normalize(vmin = T_color_fred, vmax = T_color_calent), s = 40)

def acutalitzar_sc(i):
    sc.set_offsets(np.column_stack((x, T_final[i])))
    sc.set_array(T_final[i])
    return sc

ani = FuncAnimation(figura, acutalitzar_sc, frames = len(T_final), interval = 10, blit = False)
plt.show()

print(T_color_calent)