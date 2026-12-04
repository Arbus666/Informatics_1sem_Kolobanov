class Oscillator:
    def __init__(self, m, k, delta, x, v):
        self.m = m
        self.k = k
        self.delta = delta
        self.x = x
        self.v = v
        self.t = 0

    def acceleration(self):
        return (-self.k * self.x - self.delta * self.v) / self.m

    def step(self, dt):
        self.v += self.acceleration() * dt
        self.x += self.v * dt
        self.t += dt

    def energy(self):
        E_k = self.m * self.v ** 2 / 2
        E_p = self.k * self.x ** 2 / 2

        return E_k + E_p