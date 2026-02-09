def longest_common_subsequence(P, Q):
    m = len(P)
    n = len(Q)

    dp = [[0] * (n + 1) for _ in range(m + 1)]

    # Build DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if P[i-1] == Q[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    lcs = []
    i, j = m, n
    while i > 0 and j > 0:
        if P[i-1] == Q[j-1]:
            lcs.append(P[i-1])
            i -= 1
            j -= 1
        elif dp[i-1][j] > dp[i][j-1]:
            i -= 1
        else:
            j -= 1

    return lcs[::-1]

print("Enter sequence P elements (space-separated):")
P = input().split()

print("Enter sequence Q elements (space-separated):")
Q = input().split()

result = longest_common_subsequence(P, Q)

print(f"\nSequence P: {P}")
print(f"Sequence Q: {Q}")
print(f"Longest Common Subsequence: {result}")
