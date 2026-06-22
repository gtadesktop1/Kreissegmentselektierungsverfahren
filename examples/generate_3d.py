import numpy as np
import matplotlib.pyplot as plt

RMAX = 15.0
K = 0.5

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection="3d")

for n in range(15):
    for m in range(15):

        D = (n + m) / 4.0

        r = RMAX * (1 - np.exp(-K * D))

        theta = n * np.pi / 15.0
        phi = m * np.pi / 15.0

        x = r * np.sin(phi) * np.cos(theta)
        y = r * np.sin(phi) * np.sin(theta)
        z = r * np.cos(phi)

        ax.scatter(x, y, z)

ax.set_title("3D Embedding")

plt.savefig("3d.png", dpi=300)
plt.show()
