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

def mat_A(gamma):
    M = np.zeros((ene,ene))
    for i in range(1,ene-1):
        M[i,i] = 2
        M[i,i-1] = M[i,i+1] = -1
    A = np.identity(ene) + (gamma/2)*M
    return A

def vect_B_CN(gamma,T_ant):
    M = np.zeros((ene,ene))
    for i in range(1,ene-1):
        M[i,i] = 2
        M[i,i-1] = M[i,i+1] = -1
    A = np.identity(ene) - (gamma/2)*M
    B = (gamma*delta_x**2)*np.ones(ene) + A @ T_ant
    return B

def temperatura_en_un_delta_t_imp(T_ant, gamma):
    T_i = T_ant
    A = mat_A(gamma)
    B = vect_B_CN(gamma,T_ant)
    for r in range(10):
        T_f = [0]*ene
        T_f[0] = T_f[ene-1] = T_c
        for i in range(1,ene-1):
            T_f[i] = (B[i] - sum(A[i,:i]*T_f[:i]) - sum(A[i,i+1:]*T_i[i+1:]))/A[i,i]
        T_i = T_f
    return T_f


def temperatura_en_t_a_imp(t_a,T_t, gamma):
    t = 0
    while t < t_a:
        T_t = temperatura_en_un_delta_t_imp(T_t, gamma)
        t = t + gamma*delta_x**2
    return T_t


x = np.linspace(0,1,ene)

for gamma in llista_gamma:
    T_en_t_a = [T*(val.x_0**2*val.p_ext/val.k) for T in temperatura_en_t_a_imp(t_a,T_t,gamma)]
    F = [f*(val.x_0**2*val.p_ext/val.k) for f in funcio_analitica_en_t(t_a,x,T_c)]
    plt.plot(x*val.x_0, T_en_t_a, color='black', linestyle='-')
    plt.plot(x*val.x_0, F, color='pink', linestyle='--')
    plt.show()
