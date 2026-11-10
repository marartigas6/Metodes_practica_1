import matplotlib.pyplot as plt
import numpy as np
from conversions import valors
from funcio_analitica import funcio_analitica_en_t

T_c = 36.5 #canviar
N = 101
delta_x = 1/(N-1)
llista_gamma = [0.51, 0.49, 0.25]
t_a = 0.025
T_t = [T_c]*N

def temperatura_en_un_delta_t(T_i, gamma):
    T_f = [0]*N
    T_f[0] = T_f[N-1] = T_c
    for i in range(N-2):
        j=i+1
        T_f[j] = T_i[j] + gamma*(T_i[j-1]-2*T_i[j]+T_i[j+1]) + gamma*delta_x**2
    return T_f


def temperatura_en_t_a(t_a,T_t, gamma):
    t = 0
    while t < t_a:
        T_t = temperatura_en_un_delta_t(T_t, gamma)
        t = t + gamma*delta_x**2
    return T_t


x = np.linspace(0,1,N)

for gamma in llista_gamma:
    plt.plot(x, temperatura_en_t_a(t_a,T_t,gamma), color='black', linestyle='-')
    plt.plot(x, funcio_analitica_en_t(t_a,x,T_c), color='pink', linestyle='--')
    plt.show()
