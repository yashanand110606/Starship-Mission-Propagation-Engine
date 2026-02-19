import matplotlib.pyplot as plt
import numpy as np

from mission.starship_mission import starship_mission


trajectory = starship_mission()

fig = plt.figure(figsize=(9,9))
ax = fig.add_subplot(111, projection="3d")

ax.plot(
    trajectory[:,0],
    trajectory[:,1],
    trajectory[:,2],
    color="cyan"
)

# Earth
ax.scatter(0,0,0,color="blue",s=200)

ax.set_box_aspect([1,1,1])
ax.set_title("Starship Mission Profile Simulation")

plt.show()
