from implementation.python.hde import HDE


def main():
    model = HDE(
        k=0.5,
        radius_max=15.0
    )

    D = model.distance(
        pr=70,
        bm25=12,
        age=8,
        trust=90,

        pr_opt=100,
        bm25_opt=15,
        age_opt=10,
        trust_opt=100
    )

    print("Distance D:")
    print(D)

    print()

    R = model.radius(D)

    print("Radius R:")
    print(R)

    print()

    point_2d = model.embed_2d(
        D=D,
        n=3
    )

    print("2D Coordinates:")
    print(point_2d)

    print()

    point_3d = model.embed_3d(
        D=D,
        n=3,
        m=5
    )

    print("3D Coordinates:")
    print(point_3d)

    print()

    point_4d = model.embed_4d(
        D=D,
        n=3,
        m=5,
        p=7
    )

    print("4D Coordinates:")
    print(point_4d)


if __name__ == "__main__":
    main()
