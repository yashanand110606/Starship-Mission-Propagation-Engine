import numpy as np

MU = 3.986004418e14
R_E = 6378137.0
J2 = 1.08263e-3


def two_body_acceleration(r):

    norm_r = np.linalg.norm(r)
    return -MU * r / norm_r**3


def j2_acceleration(r):

    x, y, z = r
    r_norm = np.linalg.norm(r)

    factor = 1.5 * J2 * MU * R_E**2 / r_norm**5

    zx = 5 * (z**2) / r_norm**2

    ax = factor * x * (zx - 1)
    ay = factor * y * (zx - 1)
    az = factor * z * (zx - 3)

    return np.array([ax, ay, az])


def state_derivative(state):

    r = state[:3]
    v = state[3:]

    a = two_body_acceleration(r) + j2_acceleration(r)

    return np.hstack((v, a))
