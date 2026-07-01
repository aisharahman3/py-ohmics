import math

def ohms_law(v=None, i=None, r=None):
    """Supply any two of V, I, R; returns the third."""
    if v is None:
        return i * r
    if i is None:
        return v / r
    if r is None:
        return v / i
    raise ValueError("give exactly two of v, i, r")

def power(v, i):
    return v * i

def series(*r):
    return sum(r)

def parallel(*r):
    return 1.0 / sum(1.0 / x for x in r)

def voltage_divider(vin, r1, r2):
    return vin * r2 / (r1 + r2)

def impedance_rlc(r, l, c, freq):
    w = 2 * math.pi * freq
    return complex(r, w * l - 1.0 / (w * c))

def resonant_frequency(l, c):
    return 1.0 / (2 * math.pi * math.sqrt(l * c))

def quality_factor(r, l, c):
    return (1.0 / r) * math.sqrt(l / c)

def rc_charge(vsrc, r, c, t):
    return vsrc * (1.0 - math.exp(-t / (r * c)))
