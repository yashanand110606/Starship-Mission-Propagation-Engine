from sgp4.api import Satrec

def load_tle(name, line1, line2):
    satellite = Satrec.twoline2rv(line1, line2)
    return satellite
