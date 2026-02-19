import numpy as np


def impulsive_burn(state, delta_v):
    """
    Apply instantaneous velocity change
    """

    new_state = state.copy()

    new_state[3:] += delta_v

    return new_state
