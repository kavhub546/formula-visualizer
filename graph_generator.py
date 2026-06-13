import numpy as np
import matplotlib.pyplot as plt

def plot_quadratic():
    x = np.linspace(-10, 10, 500)
    y = x**2 + 5*x + 6

    plt.figure(figsize=(6,4))
    plt.plot(x, y)
    plt.grid(True)

    plt.savefig("graph.png")
    plt.close()
    
    
    