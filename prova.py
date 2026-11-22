import numpy as np

errors_euler = np.load("errors_euler_explicit.npy")
a, b, c = errors_euler
print(a)   # errors té forma (3, ene)