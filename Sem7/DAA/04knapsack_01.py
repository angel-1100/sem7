
def solve_knapsack():

    val = [50, 100, 150, 200]  # Value array
    wt = [8, 16, 32, 40]       # Weight array

    W = 64
    n = len(val) - 1

    def knapsack(W, n):

        # Base case
        if n < 0 or W <= 0:
            return 0

        # If item weight is greater than available capacity
        if wt[n] > W:
            return knapsack(W, n - 1)

        else:
            # Maximum of including or excluding the item
            return max(
                val[n] + knapsack(W - wt[n], n - 1),
                knapsack(W, n - 1)
            )

    print("Maximum value =", knapsack(W, n))


if __name__ == "__main__":
    solve_knapsack()
