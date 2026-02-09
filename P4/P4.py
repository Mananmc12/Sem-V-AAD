def min_coins(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0

    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else -1


if __name__ == "__main__":
    n = int(input("Enter number of coin types: "))

    coins = []
    for i in range(n):
        c = int(input(f"Enter coin value {i+1}: "))
        coins.append(c)

    amount = int(input("\nEnter amount you want to make: "))

    result = min_coins(coins, amount)
    print(f"\nMinimum coins required for Rs. {amount}: {result}")
    print("\nComparative Analysis (1 to 20):")
    for test_amount in range(1, 21):
        print(f"Rs. {test_amount}: {min_coins(coins, test_amount)} coins")
