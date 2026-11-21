
import numpy as np 

class Valors:
    def __init__(self):
        self.ene = 101
        self.gamma1 = 0.51
        self.gamma_bo = 0.25
        self.d = 0.02
        self.T_c = 36.5+273.15
        self.delta_x = self.d / (self.ene - 1)

        self.c_v = 3698
        self.rho = 1081
        self.k = 0.56
        self.alpha = self.k / (self.c_v * self.rho)

        self.sigma = 0.472
        self.v_eff2 = 40**2/2
        self.p_ext = self.sigma * self.v_eff2 / (self.d**2)

        self.x_0 = 0.02
        self.t_0 = self.x_0**2 / self.alpha
        self.T_zero = self.p_ext * self.x_0**2 / self.k

        self.T_extrem_adim = self.T_c / self.T_zero
        self.delta_x_adim = self.delta_x / self.x_0
        self.delta_t_adim = self.gamma1 * self.delta_x_adim**2
        self.delta_t_adim_bo = self.gamma_bo * self.delta_x_adim**2


val = Valors()

#print(val.t_0,val.t_0*0.025)
#print(val.T_zero,val.t_0,val.x_0)
#print(val.T_c)
#print(val.T_zero)
#print(val.T_extrem_adim)
#print(val.p_ext)
#print(val.delta_t_adim,val.delta_x_adim)
#print(val.T_c/val.T_zero)