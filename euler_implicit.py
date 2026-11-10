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

def temperatura_en_un_delta_t_imp(T_anterior, gamma):
    T_i = T_anterior
    for r in range(100):
        T_f = [0]*ene
        T_f[0] = T_f[ene-1] = T_c
        for i in range(ene-2):
            j = i + 1
            T_f[j] = (gamma*delta_x**2 + T_i[j] + gamma*T_f[j-1] + gamma*T_i[j+1])/(2*gamma+1)      
        T_i = T_f
    return T_f

'''
def temperatura_en_un_delta_t_imp(T_i, gamma):
    T_f = [0]*ene
    T_f[0] = T_f[ene-1] = T_c
    for i in range(ene-2):
        j = i + 1
        T_f[j] = (gamma*delta_x**2 + T_i[j] + gamma*T_f[j-1] + gamma*T_i[j+1])/(2*gamma+1)
    return T_f
'''

def temperatura_en_t_a_imp(t_a,T_t, gamma):
    t = 0
    while t < t_a:
        T_t = temperatura_en_un_delta_t_imp(T_t, gamma)
        t = t + gamma*delta_x**2
    return T_t


x = np.linspace(0,1,ene)

for gamma in llista_gamma:
    plt.plot(x, temperatura_en_t_a_imp(t_a,T_t,gamma), color='black', linestyle='-')
    plt.plot(x, funcio_analitica_en_t(t_a,x,T_c), color='pink', linestyle='--')
    plt.show()
