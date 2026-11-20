import numpy as np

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

