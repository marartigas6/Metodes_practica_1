import matplotlib.pyplot as plt
import numpy as np
from a_conversions import Valors
val=Valors()

# Definim els valors necessaris de Valors i les posicions normalitzades.
ene = val.ene
x = np.linspace(0,1,ene)

# Importem els fitxers que contenen el errors adimensionalitzats
errors_exp = np.load("errors_euler_explicit.npy")
err_exp_49, err_exp_25 = errors_exp
errors_impl = np.load("errors_euler_implicit.npy")
err_imp_1, err_imp_05 = errors_impl
errors_crank = np.load("errors_crank_nicholson.npy")
err_crank_1, err_crank_05 = errors_crank

# Fem una gràfica de comparació dels errors del mètode d'Euler explícit per a cada gamma per la qual la solució convergeix.
print('Error numèric Euler Explicit')
plt.plot(x, err_exp_49, color='firebrick', linestyle='--', label='Explícit 0.49')
plt.plot(x, err_exp_25, color='darkorange', linestyle='--', label='Explícit 0.25')
plt.grid(False)
plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
plt.legend(frameon = True)
plt.xlabel('Posició (adimensional)')
plt.ylabel('Error absolut (adimensional)')
plt.show()

# Fem una gràfica de comparació dels errors del mètode d'Euler implicit per a cada gamma.
print("Error numèric Euler Implícit")
plt.plot(x, err_imp_1, color='purple', linestyle='--', label='Implícit 1')
plt.plot(x, err_imp_05, color='slateblue', linestyle='--', label='Implícit 0.5')
plt.grid(False)
plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
plt.legend(frameon = True)
plt.xlabel('Posició (adimensional)')
plt.ylabel('Error absolut (adimensional)')
plt.show()

# Fem una gràfica de comparació dels errors del mètode de Crank Nicolson per a cada gamma.
print("Error numèric Crank Nicholson")
plt.plot(x, err_crank_1, color='green', linestyle='--', label='Crank 1')
plt.plot(x, err_crank_05, color='gold', linestyle='--', label='Crank 0.5')
plt.grid(False)
plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
plt.legend(frameon = True)
plt.xlabel('Posició (adimensional)')
plt.ylabel('Error absolut (adimensional)')
plt.show()

# Fem una gràfica de comparació dels errors de tots els mètodes i gammes. 
print("Error numèric en la temperatura per cada mètode en funció de la posició")
plt.plot(x, err_exp_49, color='firebrick', linestyle='--', label='Explícit 0.49')
plt.plot(x, err_exp_25, color='darkorange', linestyle='--', label='Explícit 0.25')
plt.plot(x, err_imp_1, color='purple', linestyle='--', label='Implícit 1')
plt.plot(x, err_imp_05, color='steelblue', linestyle='--', label='Implícit 0.5')
plt.plot(x, err_crank_1, color='green', linestyle='--', label='Crank 1')
plt.plot(x, err_crank_05, color='gold', linestyle='--', label='Crank 0.5')
plt.grid(False)
plt.tick_params(axis ='both', direction = 'in', top = True, right = True)
plt.ticklabel_format(axis = 'x', style='sci', scilimits=(0, 0))
plt.legend(frameon = True)
plt.xlabel('Posició (adimensional)')
plt.ylabel('Error absolut (adimensional)')
plt.show()

#mostrem els errors màxims per a tots els mètodes i gammes.
print("Euler explícit. Errors màxims per a: Gamma 0.49: ",np.max(err_exp_49), ", Gamma 0.25: ",np.max(err_exp_25))
print("Euler implícit. Errors màxims per a: Gamma 1: ",np.max(err_imp_1), ", Gamma 0.5: ",np.max(err_imp_05))
print("Crank Nicholson. Errors màxims per a: Gamma 1: ",np.max(err_crank_1), ", Gamma 0.5: ",np.max(err_crank_05))
