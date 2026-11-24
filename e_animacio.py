import numpy as np
import matplotlib.pyplot as plt
from matplotlib.cm import ScalarMappable
from matplotlib.animation import FuncAnimation
from a_conversions import Valors
from a_definicions import temperatura_en_un_delta_t_euler_explicit

# Definim els valors necessaris de Valors, la temperatura a t = 0 i les posicions normalitzades.
val=Valors()
T_c = val.T_extrem_adim
ene = val.ene
delta_x = val.delta_x_adim
gamma = 0.25
T_t = [T_c]*ene
T_zero = val.T_zero
x_0 = val.x_0
x = np.linspace(0,1,ene)

# Importem el fitxer que conte el temps final adimensionalitzat.
t_sol = np.load('temps_optim_adimensional.npy')

# Apliquem la funció temperatura_en_un_delta_t_euler_explicit de definicions fins que s'arribi al temps solució, 
# guardant el temps i les temperatures de cada pas de temps.
def temperatura_en_molts_T(t_sol,T_t, gamma):
    T_per_cada_temps = [list(T_t)]
    t = 0
    while t < t_sol:
        T_t = temperatura_en_un_delta_t_euler_explicit(T_c, T_t, gamma, ene, delta_x)
        t = t + gamma*delta_x**2
        T_per_cada_temps.append(T_t.copy())
    return T_per_cada_temps

# Definim la matriu que guarda les llistes de temperatures per a tots els temps fins la solució, i dimensionalitzem les dues variables.
T_total = np.array(temperatura_en_molts_T(t_sol,T_t, gamma))
T_total_real = [T_zero*T-273.15  for T in T_total]
x_real = x*x_0

# Creem la figura que contindrà l'animació, i definim el rang de colors per a les temperatures i entre quines temperatures estaran.
figura, ax = plt.subplots()
colors = plt.cm.hot_r
T_color_fred = 35
T_color_calent = 55
norma = plt.Normalize(vmin = T_color_fred, vmax = T_color_calent)
color_inicial = colors(norma(T_c*T_zero - 273.15))

# Per a cada posició, creem una linia vertical del color assignat a la temperatura inicial a aquella posició.
linies_colors = []
for i in range(ene):
    linia = ax.axvline(x_real[i], color = color_inicial, linewidth = 5)
    linies_colors.append(linia)

# Creem les linies que delimiten la regió afectada i l titol de l'animació.
linia1 = ax.axvline(0.375*x_0, color='grey', linewidth=2, label = 'canvi de zona')
linia2 = ax.axvline(0.635*x_0, color='grey', linewidth=2)
llegenda = ax.legend(handles=[linia1], loc='upper right', framealpha=1)
llegenda.set_zorder(10)
titol = ax.set_title("Evolució de la temperatura fins al temps òptim")

# Definim la funció que assigna el color que li toca a cada linia segons la temperatura, per a cada instant de temps.
sm = ScalarMappable(cmap = colors, norm = norma)
figura.colorbar(sm, ax = ax, label='Temperatura (°C)')
def actualitzar_linies(i):
    for j, linia in enumerate(linies_colors):
        linia.set_color(colors(norma(T_total_real[i][j])))
    return linies_colors + [linia1, linia2, llegenda]

# Apliquem la funció actualitzar_linies en forma d'animació (a cada frame es mostra el següent conjunt de linies de colors).
ani = FuncAnimation(figura, actualitzar_linies, frames = len(T_total_real), interval = 1, blit = True)
ax.set_xlim(0,x_real[-1])
ax.set_xlabel('Posició (m)')
ax.set_ylim(0,1)
ax.get_yaxis().set_visible(False)
ax.ticklabel_format(axis = 'both', style='sci', scilimits=(0, 0))
plt.show()

# Guardem la animació a un arxiu .mp4
ani.save("solucio_animacio.gif", writer="pillow", fps=30, dpi=200)
