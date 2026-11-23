import matplotlib.pyplot as plt
import numpy as np
from a_conversions import Valors
from a_definicions import funcio_analitica_en_t, temperatura_en_un_delta_t_euler_explicit


val=Valors()
T_c = val.T_extrem_adim
ene = val.ene
delta_x = val.delta_x_adim
llista_gamma = [0.51, 0.49, 0.25]
t_a = 0.025
T_t = [T_c]*ene
x = np.linspace(0,1,ene)


def temperatura_en_t_a(t_a,T_t, gamma):
    n_passos = round(t_a/(gamma*delta_x**2))
    for i in range(n_passos):
        T_t = temperatura_en_un_delta_t_euler_explicit(T_c, T_t, gamma, ene, delta_x)
    return T_t


errors_tot = []

for gamma in llista_gamma:
    dt_adim = gamma*delta_x**2
    print("Gamma=",gamma, ": dx (dimensions) =",delta_x*val.x_0, ", dt (dimensions) =",dt_adim*val.t_0)

    numerica = [(T*(val.x_0**2*val.p_ext/val.k) - 273.15) for T in temperatura_en_t_a(t_a,T_t,gamma)]
    analitica = [(f*(val.x_0**2*val.p_ext/val.k) - 273.15) for f in funcio_analitica_en_t(t_a,x,T_c)]
    
    print(f'Temperatura a T_a per a gamma = {gamma}')
    plt.plot(x*val.x_0, numerica, color='sandybrown', linestyle='-', label = 'solució numèrica' )
    plt.plot(x*val.x_0, analitica, color='black', linestyle=(0,(5,10)), label = 'solució analítica')
    plt.grid(False)
    plt.tick_params(axis ='both', direction = 'in', top = True, right = 'True')
    plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
    plt.legend(frameon = True)
    plt.xlabel('Posició (m)')
    plt.ylabel('Temperatura (ºC)')
    plt.show()

    if gamma < 0.5:
        errors = []
        for i in range(ene):
            errors.append(np.abs(numerica[i]-analitica[i]))
        errors_tot.append(errors)

        print(f'Error per a gamma = {gamma}')
        plt.plot(x*val.x_0, errors, color='black', linestyle='-')
        plt.grid(False)
        plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
        plt.ticklabel_format(axis = 'both', style='sci', scilimits=(0, 0))
        plt.xlabel('Posició (m)')
        plt.ylabel('Temperatura (ºC)')
        plt.show()

        
np.save("errors_euler_explicit.npy", np.array(errors_tot))


