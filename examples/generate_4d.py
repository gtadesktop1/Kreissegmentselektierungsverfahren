import numpy as np
import matplotlib.pyplot as plt

RMAX = 15.0
K = 0.5

fig = plt.figure(figsize=(8, 8))
ax = fig.add_subplot(111, projection="3d")

for n in range(10):
    for m in range(10):
        for p in range(10):

            D = (n + m + p) / 5.0

            r = RMAX * (1 - np.exp(-K * D))

            theta = n * np.pi / 15.0
            phi = m * np.pi / 15.0
            psi = p * np.pi / 15.0

            x = (
                r
                * np.sin(psi)
                * np.sin(phi)
                * np.cos(theta)
            )

            y = (
                r
                * np.sin(psi)
                * np.sin(phi)
                * np.sin(theta)
            )

            z = (
                r
                * np.sin(psi)
                * np.cos(phi)
            )

            w = r * np.cos(psi)

            ax.scatter(x, y, z)

ax.set_title("4D Embedding (3D Projection)")

plt.savefig("4d.png", dpi=300)
plt.show()
