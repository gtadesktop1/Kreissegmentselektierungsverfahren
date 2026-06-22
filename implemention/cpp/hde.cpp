#include <cmath>
#include <iostream>
#include <tuple>

class HDE
{
public:
double k;
double radius_max;

```
double w1, w2, w3, w4;
double sigma1, sigma2, sigma3, sigma4;

HDE(
    double k_ = 1.0,
    double radius_max_ = 15.0
)
    : k(k_),
      radius_max(radius_max_),
      w1(1.0),
      w2(1.0),
      w3(1.0),
      w4(1.0),
      sigma1(1.0),
      sigma2(1.0),
      sigma3(1.0),
      sigma4(1.0)
{}

double distance(
    double pr,
    double bm25,
    double age,
    double trust,
    double pr_opt,
    double bm25_opt,
    double age_opt,
    double trust_opt
)
{
    double d1 =
        w1 *
        std::pow(
            std::max(0.0, pr_opt - pr),
            2.0
        ) /
        (2.0 * sigma1 * sigma1);

    double d2 =
        w2 *
        std::pow(
            std::log1p(bm25)
            - std::log1p(bm25_opt),
            2.0
        ) /
        (2.0 * sigma2 * sigma2);

    double d3 =
        w3 *
        std::pow(
            std::max(0.0, age_opt - age),
            2.0
        ) /
        (2.0 * sigma3 * sigma3);

    double d4 =
        w4 *
        std::pow(
            std::max(0.0, trust_opt - trust),
            2.0
        ) /
        (2.0 * sigma4 * sigma4);

    return d1 + d2 + d3 + d4;
}

double radius(double D)
{
    return radius_max *
           (1.0 - std::exp(-k * D));
}

std::pair<double, double>
embed2D(double D, int n)
{
    double r = radius(D);

    double theta =
        n * M_PI / 15.0;

    return {
        r * std::cos(theta),
        r * std::sin(theta)
    };
}

std::tuple<double, double, double>
embed3D(double D, int n, int m)
{
    double r = radius(D);

    double theta =
        n * M_PI / 15.0;

    double phi =
        m * M_PI / 15.0;

    return {
        r * std::sin(phi) * std::cos(theta),
        r * std::sin(phi) * std::sin(theta),
        r * std::cos(phi)
    };
}

std::tuple<double, double, double, double>
embed4D(double D, int n, int m, int p)
{
    double r = radius(D);

    double theta =
        n * M_PI / 15.0;

    double phi =
        m * M_PI / 15.0;

    double psi =
        p * M_PI / 15.0;

    return {
        r * std::sin(psi) * std::sin(phi) * std::cos(theta),
        r * std::sin(psi) * std::sin(phi) * std::sin(theta),
        r * std::sin(psi) * std::cos(phi),
        r * std::cos(psi)
    };
}
```

};

int main()
{
HDE model(0.5);

```
double D =
    model.distance(
        70,
        12,
        8,
        90,
        100,
        15,
        10,
        100
    );

std::cout
    << "D = "
    << D
    << std::endl;

return 0;
```

}

