import numpy as np

R_E = 6378137.0  # Earth radius (m)


def ecef_to_latlon(r):

    x, y, z = r

    lon = np.arctan2(y, x)

    r_xy = np.sqrt(x**2 + y**2)

    lat = np.arctan2(z, r_xy)

    return np.degrees(lat), np.degrees(lon)
