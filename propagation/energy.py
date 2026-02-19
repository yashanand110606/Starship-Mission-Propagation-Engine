import numpy as np

MU = 3.986004418e14

def orbital_energy(state):

    r = state[:3]
    v = state[3:]

    kinetic = 0.5 * np.dot(v, v)
    potential = -MU / np.linalg.norm(r)

    return kinetic + potential

