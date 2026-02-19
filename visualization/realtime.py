import matplotlib.pyplot as plt
import numpy as np


def realtime_animation(propagator, initial_state, dt):

    state = initial_state.copy()

    plt.ion()

    fig = plt.figure("MissionPropagationEngine Viewer")
    ax = fig.add_subplot(111, projection="3d")

    # Enable interactive controls
    plt.rcParams['toolbar'] = 'toolmanager'

    path = []

    # initial zoom scale
    scale = 8e6

    while plt.fignum_exists(fig.number):

        state = propagator(state, dt)
        r = state[:3]

        path.append(r)

        data = np.array(path)

        ax.clear()

        # ---- Orbit ----
        ax.plot(data[:, 0], data[:, 1], data[:, 2],
                color="cyan", linewidth=1.5)

        # ---- Earth ----
        ax.scatter(0, 0, 0, color="blue", s=80)

        # ---- Zoomable limits ----
        ax.set_xlim(-scale, scale)
        ax.set_ylim(-scale, scale)
        ax.set_zlim(-scale, scale)

        ax.set_xlabel("X")
        ax.set_ylabel("Y")
        ax.set_zlabel("Z")

        ax.set_title("Realtime Orbit — Scroll to Zoom | Drag to Rotate")

        plt.pause(0.001)

    plt.ioff()
    plt.show()