import math

class HDE:
def **init**(
self,
k=1.0,
radius_max=15.0,
w1=1.0,
w2=1.0,
w3=1.0,
w4=1.0,
sigma1=1.0,
sigma2=1.0,
sigma3=1.0,
sigma4=1.0,
):
self.k = k
self.radius_max = radius_max

```
    self.w1 = w1
    self.w2 = w2
    self.w3 = w3
    self.w4 = w4

    self.sigma1 = sigma1
    self.sigma2 = sigma2
    self.sigma3 = sigma3
    self.sigma4 = sigma4

def distance(
    self,
    pr,
    bm25,
    age,
    trust,
    pr_opt,
    bm25_opt,
    age_opt,
    trust_opt,
):
    d1 = self.w1 * (
        max(0.0, pr_opt - pr) ** 2
    ) / (2.0 * self.sigma1**2)

    d2 = self.w2 * (
        (
            math.log1p(bm25)
            - math.log1p(bm25_opt)
        )
        ** 2
    ) / (2.0 * self.sigma2**2)

    d3 = self.w3 * (
        max(0.0, age_opt - age) ** 2
    ) / (2.0 * self.sigma3**2)

    d4 = self.w4 * (
        max(0.0, trust_opt - trust) ** 2
    ) / (2.0 * self.sigma4**2)

    return d1 + d2 + d3 + d4

def radius(self, D):
    return self.radius_max * (
        1.0 - math.exp(-self.k * D)
    )

def embed_2d(self, D, n):
    r = self.radius(D)

    theta = n * math.pi / 15.0

    x = r * math.cos(theta)
    y = r * math.sin(theta)

    return (x, y)

def embed_3d(self, D, n, m):
    r = self.radius(D)

    theta = n * math.pi / 15.0
    phi = m * math.pi / 15.0

    x = r * math.sin(phi) * math.cos(theta)
    y = r * math.sin(phi) * math.sin(theta)
    z = r * math.cos(phi)

    return (x, y, z)

def embed_4d(self, D, n, m, p):
    r = self.radius(D)

    theta = n * math.pi / 15.0
    phi = m * math.pi / 15.0
    psi = p * math.pi / 15.0

    x = (
        r
        * math.sin(psi)
        * math.sin(phi)
        * math.cos(theta)
    )

    y = (
        r
        * math.sin(psi)
        * math.sin(phi)
        * math.sin(theta)
    )

    z = (
        r
        * math.sin(psi)
        * math.cos(phi)
    )

    w = r * math.cos(psi)

    return (x, y, z, w)
```

if **name** == "**main**":
model = HDE(k=0.5)

```
D = model.distance(
    pr=70,
    bm25=12,
    age=8,
    trust=90,
    pr_opt=100,
    bm25_opt=15,
    age_opt=10,
    trust_opt=100,
)

print("D =", D)
print("2D =", model.embed_2d(D, 3))
print("3D =", model.embed_3d(D, 3, 5))
print("4D =", model.embed_4d(D, 3, 5, 7))
```

