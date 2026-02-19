import numpy as np
import math


def rotation_z(theta):
    """
    Rotation matrix about Z axis
    """

    c = math.cos(theta)
    s = math.sin(theta)

    return np.array([
        [c,  s, 0],
        [-s, c, 0],
        [0,  0, 1]
    ])


def eci_to_ecef(r_eci, gmst_angle):
    """
    Convert position vector:
    ECI -> Earth Fixed (ECEF)
    """

    R = rotation_z(gmst_angle)

    return R @ r_eci
