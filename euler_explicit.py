T_c = 36.5 #canviar
N = 101
delta_x = 1/(N-1)
gamma = 0.51
t = 0

T_t = [T_c]*N


def temperatura_en_un_delta_t(T_i, gamma):
    T_f = [0]*N
    T_f[0] = T_f[N-1] = T_c
    for i in range(N-2):
        j=i+1
        T_f[j] = T_i[j] + gamma*(T_i[j-1]-2*T_i[j]+T_i[j+1]) + gamma*delta_x**2
    return T_f


while t < 0.025:
    T_t = temperatura_en_un_delta_t(T_t, gamma)
    t = t + gamma*delta_x**2

 


print(T_t)
