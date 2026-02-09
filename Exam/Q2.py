def min_coins(coins, amount):
    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)
    return dp[amount] if dp[amount] != float('inf') else 0
if __name__ == "__main__":
    coins = [2, 4, 5]
    amount = 7
    print("Required Coins:",min_coins(coins, amount))
    print("Amount\t|Min Coins")
    for amt in range(amount + 1):
        print(f"{amt}\t|\t{min_coins(coins, amt)}")