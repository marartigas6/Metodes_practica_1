import matplotlib.pyplot as plt
import numpy as np
from a_conversions import Valors
from a_definicions import funcio_analitica_en_t

val=Valors()
T_c = val.T_extrem_adim
T_zero = val.T_zero
ene = val.ene
delta_x = val.delta_x_adim
llista_gamma = [1, 0.5]
t_a = 0.025
T_t = [T_c]*ene

def mat_M():
    M = np.zeros((ene,ene))
    for i in range(1,ene-1):
        M[i,i] = 2
        M[i,i-1] = M[i,i+1] = -1
    return M

def vect_B_CN(M, gamma,T_ant):
    A = np.identity(ene) - (gamma/2)*M
    B = (gamma*delta_x**2)*np.ones(ene) + A @ T_ant
    return B

def temperatura_en_un_delta_t_cn(A,T_ant, gamma):
    T_i = T_ant
    M = mat_M()
    B = vect_B_CN(M, gamma,T_ant)
    error_max = 1
    while error_max > 10**(-15):
        T_f = [0]*ene
        T_f[0] = T_f[ene-1] = T_c
        for i in range(1,ene-1):
            T_f[i] = (B[i] - sum(A[i,:i]*T_f[:i]) - sum(A[i,i+1:]*T_i[i+1:]))/A[i,i]
        error_max =np.max(np.abs(np.array(T_f) - np.array(T_i)))
        T_i = T_f
    return T_f


def temperatura_en_t_a_cn(t_a, T_t, gamma):
    M = mat_M()
    A = np.identity(ene) + (gamma/2)*M
    n_passos = round(t_a/(gamma*delta_x**2))
    for i in range(n_passos):
        T_t = temperatura_en_un_delta_t_cn(A,T_t, gamma)
    return T_t


x = np.linspace(0,1,ene)

errors_adim = []
analitica_adim = funcio_analitica_en_t(t_a,x,T_c)
analitica = [(f*T_zero - 273.15) for f in analitica_adim]

for gamma in llista_gamma:
    dt_adim = gamma*delta_x**2
    print("Gamma=",gamma, ": dx (dimensions) =",delta_x*val.x_0, ", dt (dimensions) =",dt_adim*val.t_0)

    numerica_adim = temperatura_en_t_a_cn(t_a,T_t,gamma)
    numerica = [(T*T_zero - 273.15) for T in numerica_adim]

    print(f'Temperatura a T_a per a gamma = {gamma}')
    plt.plot(x*val.x_0, numerica, color='yellowgreen', linestyle='-', label = 'solució numèrica' )
    plt.plot(x*val.x_0, analitica, color='black', linestyle='--', label = 'solució analítica')
    plt.grid(False)
    plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
    plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
    plt.legend(frameon = True)
    plt.xlabel('Posició (m)')
    plt.ylabel('Temperatura (ºC)')
    plt.show()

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
    

np.save("errors_crank_nicholson.npy", np.array(errors_adim))
