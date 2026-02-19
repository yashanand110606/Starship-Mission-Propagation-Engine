import numpy as np
import matplotlib.pyplot as plt


def draw_earth(ax):

    R = 6371e3

    u = np.linspace(0, 2*np.pi, 60)
    v = np.linspace(0, np.pi, 30)

    x = R*np.outer(np.cos(u), np.sin(v))
    y = R*np.outer(np.sin(u), np.sin(v))
    z = R*np.outer(np.ones(np.size(u)), np.cos(v))

    ax.plot_surface(x, y, z, color='blue', alpha=0.3)


def plot_orbits(sat_positions):

    fig = plt.figure(figsize=(8,8))
    ax = fig.add_subplot(111, projection='3d')

    draw_earth(ax)

    colors = ['red','yellow','cyan','magenta','lime','white']

    for i, pos in enumerate(sat_positions):
        ax.plot(
            pos[:,0],
            pos[:,1],
            pos[:,2],
            color=colors[i % len(colors)]
        )

    ax.set_xlabel("X")
    ax.set_ylabel("Y")
    ax.set_zlabel("Z")

    ax.set_box_aspect([1,1,1])

    plt.title("MissionPropagationEngine — Multi Satellite Orbits")

    plt.show()
