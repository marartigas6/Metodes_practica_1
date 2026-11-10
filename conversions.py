

class Valors:
    def __init__(self):
        self.c_v = 3698
        self.rho = 1081
        self.k = 0.56
        self.alpha = self.k / (self.c_v * self.rho)
        self.sigma = 0.472

        self.x_0 = 2
        self.t_0 = 4 / self.alpha


val = Valors()


print(val.c_v)