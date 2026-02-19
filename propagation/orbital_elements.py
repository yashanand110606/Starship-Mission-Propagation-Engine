import numpy as np

MU = 3.986004418e14


def orbital_elements(state):

    r = state[:3]
    v = state[3:]

    r_norm = np.linalg.norm(r)
    v_norm = np.linalg.norm(v)

    h = np.cross(r, v)
    h_norm = np.linalg.norm(h)

    k = np.array([0, 0, 1])

    n = np.cross(k, h)
    n_norm = np.linalg.norm(n)

    e_vec = (np.cross(v, h)/MU) - (r/r_norm)
    e = np.linalg.norm(e_vec)

    # inclination
    i = np.arccos(h[2]/h_norm)

    # RAAN
    RAAN = np.arccos(n[0]/n_norm)
    if n[1] < 0:
        RAAN = 2*np.pi - RAAN

    return np.degrees(i), np.degrees(RAAN), e
