k1, m, k2, p2, n2 = map(int, input().split())

if k2 <= (p2 - 1) * m * 4 + (n2 - 1) * 4:
    print(-1, -1)
else:
    if p2 == 1 and n2 == 1:
        if k2 == 1:
            print(1 if k1 == 1 else 0, 1 if k1 <= 1 else 0)
        else:
            print(0, 0)
    else:
        apartments_per_floor = (k2 - 1) // ((p2 - 1) * m + n2 - 1) if False else 0

        low = (k2 - 1) // ((p2 - 1) * m + n2 - 1) if (p2 - 1) * m + n2 - 1 > 0 else 0
        high = k2
        candidates = []

        for x in range(1, k2 + 1):
            p = (k2 - 1) // (m * x) + 1
            n = ((k2 - 1) % (m * x)) // x + 1

            if p == p2 and n == n2:
                candidates.append(x)

        if not candidates:
            print(-1, -1)
        else:
            x_min = min(candidates)
            x_max = max(candidates)

            p1_min = (k1 - 1) // (m * x_max) + 1
            p1_max = (k1 - 1) // (m * x_min) + 1

            n1_min = ((k1 - 1) % (m * x_max)) // x_max + 1
            n1_max = ((k1 - 1) % (m * x_min)) // x_min + 1

            print(p1_min if p1_min == p1_max else 0,
                  n1_min if n1_min == n1_max else 0)