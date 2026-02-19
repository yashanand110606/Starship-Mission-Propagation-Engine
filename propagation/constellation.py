import numpy as np


def rotation_z(angle):

    c = np.cos(angle)
    s = np.sin(angle)

    return np.array([
        [c, -s, 0],
        [s,  c, 0],
        [0,  0, 1]
    ])


def create_starship_planes(num_ships, altitude):

    R_E = 6371e3
    r_mag = R_E + altitude

    v_mag = np.sqrt(3.986004418e14 / r_mag)

    ships = []

    for k in range(num_ships):

        RAAN = 2*np.pi*k/num_ships

        r0 = np.array([r_mag, 0, 0])
        v0 = np.array([0, v_mag, 0])

        R = rotation_z(RAAN)

        r_rot = R @ r0
        v_rot = R @ v0

        state = np.hstack((r_rot, v_rot))

        ships.append(state)

    return ships
