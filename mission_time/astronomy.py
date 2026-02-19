from datetime import datetime
import math


def julian_date(dt: datetime):
    """
    Convert UTC datetime → Julian Date
    """

    year = dt.year
    month = dt.month
    day = dt.day

    hour = dt.hour
    minute = dt.minute
    second = dt.second + dt.microsecond * 1e-6

    if month <= 2:
        year -= 1
        month += 12

    A = int(year / 100)
    B = 2 - A + int(A / 4)

    JD_day = int(365.25 * (year + 4716))
    JD_month = int(30.6001 * (month + 1))

    frac_day = (hour + minute/60 + second/3600) / 24

    JD = JD_day + JD_month + day + B - 1524.5 + frac_day

    return JD

def gmst(jd):
    """
    Greenwich Mean Sidereal Time (radians)
    """

    T = (jd - 2451545.0) / 36525.0

    gmst_deg = (
        280.46061837
        + 360.98564736629 * (jd - 2451545.0)
        + 0.000387933 * T**2
        - T**3 / 38710000.0
    )

    gmst_deg %= 360.0

    return math.radians(gmst_deg)
