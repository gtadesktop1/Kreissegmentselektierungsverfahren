# Mathematical Properties of the Generalized Hyperspherical Distance Embedding Framework

## Definitions

Let

\[
D =
w_1 \cdot \frac{\max(0,x_{1,opt}-x_1)^2}{2\sigma_1^2}
+
w_2 \cdot \frac{\max(0,x_{2,opt}-x_2)^2}{2\sigma_2^2}
+
\cdots
+
w_n \cdot \frac{\max(0,x_{n,opt}-x_n)^2}{2\sigma_n^2}
\]

with

\[
w_i > 0
\]

and

\[
\sigma_i > 0.
\]

Define

\[
R(D)
=
R_{max}
\left(
1-e^{-kD}
\right)
\]

for

\[
R_{max}>0,
\quad
k>0.
\]

---

# Theorem 1 (Non-Negativity)

For all admissible parameter values:

\[
D \ge 0.
\]

## Proof

Each term

\[
\max(0,x_{i,opt}-x_i)^2
\]

is non-negative.

Since

\[
w_i>0
\]

and

\[
2\sigma_i^2>0,
\]

every summand is non-negative.

A sum of non-negative values is non-negative.

Therefore

\[
D \ge 0.
\]

Q.E.D.

---

# Theorem 2 (Bounded Radius)

For all finite values of D:

\[
0
\le
R(D)
<
R_{max}.
\]

## Proof

Because

\[
D \ge 0,
\]

it follows that

\[
e^{-kD}
\in
(0,1].
\]

Therefore

\[
0
\le
1-e^{-kD}
<
1.
\]

Multiplying by

\[
R_{max}
\]

gives

\[
0
\le
R(D)
<
R_{max}.
\]

Q.E.D.

---

# Theorem 3 (Zero-Distance Property)

If

\[
D=0
\]

then

\[
R=0.
\]

## Proof

Substituting:

\[
R
=
R_{max}
(1-e^{-k\cdot0})
=
R_{max}(1-1)
=
0.
\]

Q.E.D.

---

# Theorem 4 (Asymptotic Saturation)

As

\[
D\rightarrow\infty
\]

the radius approaches

\[
R_{max}.
\]

## Proof

Since

\[
\lim_{D\to\infty}
e^{-kD}
=
0,
\]

we obtain

\[
\lim_{D\to\infty}
R(D)
=
R_{max}.
\]

Q.E.D.

---

# Theorem 5 (Monotonicity)

The radius is strictly increasing in D.

## Proof

Differentiate:

\[
R(D)
=
R_{max}
(1-e^{-kD}).
\]

Then

\[
\frac{dR}{dD}
=
kR_{max}e^{-kD}.
\]

Since

\[
k>0,
\quad
R_{max}>0,
\quad
e^{-kD}>0,
\]

it follows that

\[
\frac{dR}{dD}
>
0.
\]

Therefore R is strictly increasing.

Q.E.D.

---

# Theorem 6 (Saturation of Growth)

The growth rate tends to zero for large D.

## Proof

From

\[
\frac{dR}{dD}
=
kR_{max}e^{-kD}
\]

we obtain

\[
\lim_{D\to\infty}
\frac{dR}{dD}
=
0.
\]

Thus radial growth saturates.

Q.E.D.

---

# Theorem 7 (Continuity)

The mapping

\[
R(D)
=
R_{max}(1-e^{-kD})
\]

is continuous.

## Proof

The exponential function is continuous.

The sum and scalar multiplication of continuous functions remain continuous.

Therefore

\[
R(D)
\]

is continuous.

Q.E.D.

---

# Corollary

The complete embedding

\[
f :
\mathbb{R}^n
\rightarrow
\mathbb{R}^d
\]

defined through the hyperspherical projections is continuous and bounded.

This follows directly from:

1. Continuity of R(D)
2. Continuity of sine and cosine
3. Closure of continuous function composition

Q.E.D.
