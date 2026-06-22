import numpy as np
import matplotlib.pyplot as plt

RMAX = 15.0
K = 0.5

points = []

for n in range(30):
    D = n / 3.0

    r = RMAX * (1 - np.exp(-K * D))

    theta = n * np.pi / 15.0

    x = r * np.cos(theta)
    y = r * np.sin(theta)

    points.append((x, y))

points = np.array(points)

plt.figure(figsize=(6, 6))
plt.scatter(points[:, 0], points[:, 1])

plt.title("2D Embedding")
plt.xlabel("x")
plt.ylabel("y")
plt.axis("equal")

plt.savefig("2d.png", dpi=300)
plt.show()
