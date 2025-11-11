# Function to solve 0/1 Knapsack problem
def knapsack(weights, values, W, n):
    # Create a 2D DP (Dynamic Programming) table, where dp[i][w] will store the maximum value
    # for the first i items with a knapsack capacity of w
    dp = [[0 for _ in range(W + 1)] for _ in range(n + 1)]

    # Build the dp table in a bottom-up manner
    for i in range(1, n + 1):  # Iterate through each item
        for w in range(W + 1):  # Iterate through each possible weight capacity
            # If the weight of the current item is less than or equal to the capacity
            if weights[i - 1] <= w:
                # The maximum value is the greater of:
                # 1. Including the current item (value[i-1] + dp[i-1][w-weights[i-1]])
                # 2. Excluding the current item (dp[i-1][w])
                dp[i][w] = max(dp[i - 1][w], values[i - 1] + dp[i - 1][w - weights[i - 1]])
            else:
                # If the item cannot be included (weight[i-1] > w), exclude it
                dp[i][w] = dp[i - 1][w]

    # The final value in dp[n][W] will be the maximum value we can achieve
    return dp[n][W]

# Example usage
weights = [2, 3, 4, 5]  # Weights of the items
values = [3, 4, 5, 6]   # Values of the items
W = 5                   # Capacity of the knapsack
n = len(weights)        # Number of items

# Call the knapsack function
max_value = knapsack(weights, values, W, n)
print(f"The maximum value that can be obtained is: {max_value}")
