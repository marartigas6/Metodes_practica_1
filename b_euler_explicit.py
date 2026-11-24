import matplotlib.pyplot as plt
import numpy as np
from a_conversions import Valors
from a_definicions import funcio_analitica_en_t, temperatura_en_un_delta_t_euler_explicit

# Definim els valors necessaris de Valors, la temperatura a t = 0 i les posicions normalitzades, i una llista on guardarem els errors.
val=Valors()
T_c = val.T_extrem_adim
T_zero = val.T_zero
x_0 = val.x_0
t_0 = val.t_0
ene = val.ene
delta_x = val.delta_x_adim

llista_gamma = [0.51, 0.49, 0.25]
t_a = 0.025
T_t = [T_c]*ene
x = np.linspace(0,1,ene)
errors_adim = []

# Apliquem la funció temperatura_en_un_delta_t_euler_explicit de definicions fins a arribar al temps t_a.
def temperatura_en_t_a_exp(t_a,T_t, gamma):
    n_passos = round(t_a/(gamma*delta_x**2))
    for _ in range(n_passos):
        T_t = temperatura_en_un_delta_t_euler_explicit(T_c, T_t, gamma, ene, delta_x)
    return T_t


for gamma in llista_gamma:
    #Calculem el temps més proper a t_a = 0,025, que és divisible entre delta_t (ho fem només aqui perquè per gamma = 0,51 i 0,49, t_a no és divisible entre delta_t)
    n_passos = round(t_a/(gamma*delta_x**2))
    t_a_modificada = n_passos*(gamma*delta_x**2)
    t_a_modificada_dim = t_a_modificada*t_0
    print(f'Temps t_a per a aquesta gamma: {t_a_modificada_dim:.2f}s. ({t_a_modificada:.5f} adimensional)')

    # Per a cada gamma, fem una gràfica de comparació de la funció analitica i la aproximada.
    analitica_adim = funcio_analitica_en_t(t_a_modificada,x,T_c)
    analitica = [(f*T_zero - 273.15) for f in analitica_adim]

    dt_adim = gamma*delta_x**2
    print("Gamma=",gamma, ": dx (dimensions) =",delta_x*val.x_0, ", dt (dimensions) =",dt_adim*val.t_0)

    numerica_adim = temperatura_en_t_a_exp(t_a_modificada,T_t,gamma)
    numerica = [(T*T_zero - 273.15) for T in numerica_adim]

    
    print(f'Temperatura a T_a per a gamma = {gamma}')
    plt.plot(x*val.x_0, numerica, color='sandybrown', linestyle='-', label = 'solució numèrica' )
    plt.plot(x*val.x_0, analitica, color='black', linestyle='--', label = 'solució analítica')
    plt.grid(False)
    plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
    plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
    plt.legend(frameon = True)
    plt.xlabel('Posició (m)')
    plt.ylabel('Temperatura (ºC)')
    plt.show()
 
    # Per a les gammes per les quals el metode convergeix, calculem els errors absoluts i en fem una gràfica.
    if gamma < 0.5:
        errors_gamma_adim = []
        for i in range(ene):
            errors_gamma_adim.append(np.abs(numerica_adim[i]-analitica_adim[i]))
        errors_gamma = [error*T_zero for error in errors_gamma_adim]   
        errors_adim.append(errors_gamma_adim)

        print(f'Error per a gamma = {gamma}')
        plt.plot(x*val.x_0, errors_gamma, color='black', linestyle='-')
        plt.grid(False)
        plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
        plt.ticklabel_format(axis = 'both', style='sci', scilimits=(0, 0))
        plt.xlabel('Posició (m)')
        plt.ylabel('Error absolut (ºC)')
        plt.show()

# Guardem els errors adimensionals a un fitxer .npy per a usar-los a la comparació d'errors.
# np.save("errors_euler_explicit.npy", np.array(errors_adim))


