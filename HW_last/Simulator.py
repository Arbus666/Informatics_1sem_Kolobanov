# Порядок данных в файле params:
# m
# k
# delta
# x
# v
# t
# dt


import matplotlib.pyplot as plt
from oscillator import Oscillator


class Simulator:
    def __init__(self, filename):
        with open(filename, "r") as file:
            m = float(file.readline())
            k = float(file.readline())
            delta = float(file.readline())
            x = float(file.readline())
            v = float(file.readline())
            self.t = float(file.readline())
            self.dt = float(file.readline())

        self.osc = Oscillator(m, k, delta, x, v)

        self.times = []
        self.positions = []
        self.velocities = []
        self.energies = []

    def run(self):
        n = round(self.t / self.dt)

        for i in range(n):
            self.times.append(self.osc.t)
            self.positions.append(self.osc.x)
            self.velocities.append(self.osc.v)
            self.energies.append(self.osc.energy())

            self.osc.step(self.dt)

        self.times.append(self.osc.t)
        self.positions.append(self.osc.x)
        self.velocities.append(self.osc.v)
        self.energies.append(self.osc.energy())

    def plot(self):
        plt.subplot(2, 2, 1)
        plt.plot(self.times, self.positions)
        plt.title("x(t)")
        plt.grid()

        plt.subplot(2, 2, 2)
        plt.plot(self.times, self.velocities)
        plt.title("v(t)")
        plt.grid()

        plt.subplot(2, 2, 3)
        plt.plot(self.times, self.energies)
        plt.title("E(t)")
        plt.grid()

        plt.subplot(2, 2, 4)
        plt.plot(self.velocities, self.positions)
        plt.title("x(v)")
        plt.grid()

        plt.tight_layout()
        plt.show()


sim = Simulator("params.txt")
sim.run()
sim.plot()