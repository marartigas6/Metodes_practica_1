import matplotlib.pyplot as plt
import numpy as np
from conversions import Valors
from funcio_analitica import funcio_analitica_en_t

val=Valors()
T_c = val.T_extrem_adim
ene = val.ene
delta_x = val.delta_x_adim
llista_gamma = [0.51, 0.49, 0.25]
t_a = 0.025
T_t = [T_c]*ene
x = np.linspace(0,1,ene)

def temperatura_en_un_delta_t(T_i, gamma):
    T_f = [0]*ene
    T_f[0] = T_f[ene-1] = T_c
    for i in range(ene-2):
        j=i+1
        T_f[j] = T_i[j] + gamma*(T_i[j-1]-2*T_i[j]+T_i[j+1]) + gamma*delta_x**2
    return T_f


def temperatura_en_t_a(t_a,T_t, gamma):
    n_passos = round(t_a/(gamma*delta_x**2))
    for i in range(n_passos):
        T_t = temperatura_en_un_delta_t(T_t, gamma)
    return T_t


errors_tot_fis = []
errors_tot_adim = []

for gamma in llista_gamma:
    dt_adim = gamma*delta_x**2
    print("Gamma=",gamma, ": dx (dimensions) =",delta_x*val.x_0, ", dt (dimensions) =",dt_adim*val.t_0)

    T_en_t_a = [(T*(val.x_0**2*val.p_ext/val.k) - 273.15) for T in temperatura_en_t_a(t_a,T_t,gamma)]
    F = [(f*(val.x_0**2*val.p_ext/val.k) - 273.15) for f in funcio_analitica_en_t(t_a,x,T_c)]

  
    # ERRORS EN VARIABLES FÍSIQUES

    errors_fis = []
    for i in range(ene):
        errors_fis.append(np.abs(T_en_t_a[i]-F[i]))
    errors_tot_fis.append(errors_fis)


    # ERRORS EN VARIABLES ADIMENSIONALS
    errors_adim = []
    for i in range(ene):
        errors_adim.append(np.abs(temperatura_en_t_a(t_a,T_t,gamma)[i]-funcio_analitica_en_t(t_a,x,T_c)[i]))
    errors_tot_adim.append(errors_adim)

    # GRÀFIC EN VARIABLES DIMENSIONALITZADES
    '''
    plt.plot(x*val.x_0, T_en_t_a, color='black', linestyle='-')
    plt.plot(x*val.x_0, F, color='pink', linestyle='--')
    plt.show()
    '''

    # GRÀFIC EN VARIABLES ADIMENSIONALS
    '''
    plt.plot(x, temperatura_en_t_a(t_a,T_t,gamma), color='black', linestyle='-')
    plt.plot(x, funcio_analitica_en_t(t_a,x,T_c), color='pink', linestyle='--')
    plt.show()
    '''


err_exp_51_fis = errors_tot_fis[0]
err_exp_49_fis = errors_tot_fis[1]
err_exp_25_fis = errors_tot_fis[2]
err_exp_51_adim = errors_tot_adim[0]
err_exp_49_adim = errors_tot_adim[1]
err_exp_25_adim = errors_tot_adim[2]

'''
plt.plot(x*val.x_0, err_exp_49_fis, color='orange')
plt.title("Error gamma 0.49")
plt.show()

plt.plot(x*val.x_0, err_exp_25_fis, color='blue')
plt.title("Error gamma 0.25")
plt.show()
'''