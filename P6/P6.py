def matrix_chain_order(p):
    n = len(p) - 1
    m = [[0] * n for _ in range(n)]
    s = [[0] * n for _ in range(n)]

    for L in range(2, n + 1):          
        for i in range(n - L + 1):
            j = i + L - 1
            m[i][j] = float('inf')

            for k in range(i, j):
                cost = m[i][k] + m[k+1][j] + p[i] * p[k+1] * p[j+1]

                if cost < m[i][j]:
                    m[i][j] = cost
                    s[i][j] = k

    return m, s


def print_optimal_parens(s, i, j):
    if i == j:
        print(f"A{i+1}", end="")
    else:
        print("(", end="")
        print_optimal_parens(s, i, s[i][j])
        print_optimal_parens(s, s[i][j] + 1, j)
        print(")", end="")


if __name__ == "__main__":
    n = int(input("Enter number of matrices: "))

    p = []
    print("Enter dimensions (p0, p1, p2, ... pn):")
    for i in range(n+1):
        val = int(input(f"Enter p{i}: "))
        p.append(val)

    m, s = matrix_chain_order(p)

    print("\nMinimum number of multiplications:", m[0][n-1])
    print("Optimal Parenthesization: ", end="")
    print_optimal_parens(s, 0, n-1)
    print()
