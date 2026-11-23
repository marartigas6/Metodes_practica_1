import numpy as np

# Definim la funció que troba analiticament la relació entre la temperatura i la posició gràcies a una serie de fourier.
# Idealment la serie hauria de tenir infinits termes, en el nostre cas s'ha calculat els primers 1000.
def funcio_analitica_en_t(t,x_list,T_c):
    T_list = []
    for x in x_list:
        suma = 0
        for i in range(1, 1000):
            terme_1 = (1-(-1)**i)/i
            terme_2 = (1-np.exp(-t*(np.pi*i)**2))/((np.pi*i)**2)
            terme_3 = np.sin(np.pi*i*x)
            suma += (terme_1*terme_2*terme_3)
        T_f = T_c + (2*suma/np.pi)
        T_list.append(T_f)
    return T_list

# Definim la funció que calcula la temperatura per a un temps en funció de l'anterior, pel metode d'Euler explicit
def temperatura_en_un_delta_t_euler_explicit(T_c, T_i, gamma, ene, delta_x):
    T_f = [0]*ene
    T_f[0] = T_f[ene-1] = T_c
    for i in range(ene-2):
        j=i+1
        T_f[j] = T_i[j] + gamma*(T_i[j-1]-2*T_i[j]+T_i[j+1]) + gamma*delta_x**2
    return T_f


