import numpy as np

from propagation.rk4 import rk4_step
from propagation.dynamics import state_derivative
from propagation.maneuvers import impulsive_burn


def propagate(state, dt, steps):

    trajectory = []

    for _ in range(steps):
        state = rk4_step(state_derivative, state, dt)
        trajectory.append(state[:3])

    return state, trajectory


def starship_mission():

    MU = 3.986004418e14

    # ---- Parking Orbit ----
    r0 = np.array([6771e3, 0, 0])  # ~400 km altitude
    v_circ = np.sqrt(MU / np.linalg.norm(r0))

    state = np.hstack((r0, [0, v_circ, 0]))

    mission_traj = []

    # 1️⃣ Parking Orbit
    state, traj = propagate(state, 10.0, 1500)
    mission_traj += traj

    # 2️⃣ Refueling Vehicle Dock (conceptual)
    # small stabilization burn
    state = impulsive_burn(state, np.array([0, 20, 0]))

    state, traj = propagate(state, 10.0, 500)
    mission_traj += traj

    # 3️⃣ Trans-Lunar Injection Burn
    delta_v_tli = np.array([0, 3100, 0])  # simplified

    state = impulsive_burn(state, delta_v_tli)

    # 4️⃣ Escape trajectory
    state, traj = propagate(state, 20.0, 3000)
    mission_traj += traj

    return np.array(mission_traj)
