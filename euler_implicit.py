import matplotlib.pyplot as plt
import numpy as np
from conversions import Valors
from funcio_analitica import funcio_analitica_en_t

val=Valors()
T_c = val.T_extrem_adim
ene = val.ene
delta_x = val.delta_x_adim
llista_gamma = [1, 0.5]
t_a = 0.025
T_t = [T_c]*ene

def temperatura_en_un_delta_t_imp(T_ant, gamma):
    T_i = T_ant
    for r in range(100):
        T_f = [0]*ene
        T_f[0] = T_f[ene-1] = T_c
        for i in range(ene-2):
            j = i + 1
            T_f[j] = (gamma*delta_x**2 + T_ant[j] + gamma*T_f[j-1] + gamma*T_i[j+1])/(2*gamma+1)      
        T_i = T_f
    return T_f


def temperatura_en_t_a_imp(t_a,T_t, gamma):
    n_passos = round(t_a/(gamma*delta_x**2))
    for i in range(n_passos):
        T_t = temperatura_en_un_delta_t_imp(T_t, gamma)
    return T_t


x = np.linspace(0,1,ene)

errors_tot = []

for gamma in llista_gamma:
    dt_adim = gamma*delta_x**2
    print("Gamma=",gamma, ": dx (dimensions) =",delta_x*val.x_0, ", dt (dimensions) =",dt_adim*val.t_0)
    numerica = [(T*(val.x_0**2*val.p_ext/val.k) - 273.15) for T in temperatura_en_t_a_imp(t_a,T_t,gamma)]
    analitica = [(f*(val.x_0**2*val.p_ext/val.k) - 273.15) for f in funcio_analitica_en_t(t_a,x,T_c)]
    '''
    plt.plot(x, numerica, color='black', linestyle='-')
    plt.plot(x, analitica, color='pink', linestyle='--')
    plt.show()
    '''

    errors = []
    for i in range(ene):
        errors.append(np.abs(numerica[i]-analitica[i]))
    errors_tot.append(errors)

err_imp_1 = errors_tot[0]
err_imp_05 = errors_tot[1]

'''
plt.plot(x*val.x_0, err_imp_1, color='orange')
plt.title("Error gamma 1")
plt.show()

plt.plot(x*val.x_0, err_imp_05, color='blue')
plt.title("Error gamma 0.5")
plt.show()
'''