
import matplotlib.pyplot as plt
import numpy as np
from euler_explicit import err_exp_25_adim, err_exp_49_adim, err_exp_25_fis, err_exp_49_fis
'''
from euler_implicit import err_imp_1, err_imp_05
from crank_nicholson import err_crank_1, err_crank_05
'''
from conversions import Valors
val=Valors()

ene = val.ene
x = np.linspace(0,1,ene)

plt.plot(x, err_exp_49_fis, color='red', linestyle='--', label='Explícit 0.49')
plt.plot(x, err_exp_25_fis, color='orange', linestyle='--', label='Explícit 0.25')
plt.title("Error numèric Euler Explícit")
plt.xlabel('Posició (m)')
plt.ylabel('Temperatura (ºC)')
plt.legend()
plt.show()

'''
plt.plot(x*val.x_0, err_imp_1, color='purple', linestyle='--', label='Implícit 1')
plt.plot(x*val.x_0, err_imp_05, color='blue', linestyle='--', label='Implícit 0.5')
plt.title("Error numèric Euler Implícit")
plt.xlabel('Posició (m)')
plt.ylabel('Temperatura (ºC)')
plt.legend()
plt.show()

plt.plot(x*val.x_0, err_crank_1, color='green', linestyle='--', label='Crank 1')
plt.plot(x*val.x_0, err_crank_05, color='yellow', linestyle='--', label='Crank 0.5')
plt.title("Error numèric Crank Nicholson")
plt.xlabel('Posició (m)')
plt.ylabel('Temperatura (ºC)')
plt.legend()
plt.show()


plt.plot(x*val.x_0, err_exp_49_adim, color='red', linestyle='--', label='Explícit 0.49')
plt.plot(x*val.x_0, err_exp_25_adim, color='orange', linestyle='--', label='Explícit 0.25')
plt.plot(x*val.x_0, err_imp_1, color='purple', linestyle='--', label='Implícit 1')
plt.plot(x*val.x_0, err_imp_05, color='blue', linestyle='--', label='Implícit 0.5')
plt.plot(x*val.x_0, err_crank_1, color='green', linestyle='--', label='Crank 1')
plt.plot(x*val.x_0, err_crank_05, color='yellow', linestyle='--', label='Crank 0.5')
plt.title("Error numèric en la temperatura per cada mètode en funció de la posició")
plt.xlabel('Posició (m)')
plt.ylabel('Temperatura (ºC)')
plt.legend()
plt.show()
'''