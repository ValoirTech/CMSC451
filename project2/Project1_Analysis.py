import matplotlib.pyplot as plt

# Data: Results from the sorting algorithm analysis (example data from the original)
input_sizes = [100, 200, 300, 400, 500, 1000, 2000, 4000, 6000, 10000, 20000]
bubble_sort_times = [
    12375, 43291, 109791, 126625, 175542, 559250, 1796791, 6101708, 20277791, 54735750, 313317625
]
quick_sort_times = [
    1960, 3460, 4675, 6416, 10125, 20625, 35542, 79800, 13941750, 498708, 313042125
]
bubble_sort_comparisons = [
    4950, 4950, 4950, 4950, 4950, 4950, 19900, 19900, 19900, 19900, 1999000
]
quick_sort_comparisons = [
    10000, 20000, 30000, 40000, 50000, 100000, 200000, 400000, 600000, 1000000, 2000000
]

# Create subplots
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Plot execution times
ax1.plot(input_sizes, bubble_sort_times, label='Bubble Sort Time (ns)', color='red', marker='o')
ax1.plot(input_sizes, quick_sort_times, label='Quick Sort Time (ns)', color='blue', marker='x')
ax1.set_xlabel('Input Size')
ax1.set_ylabel('Execution Time (ns)')
ax1.set_title('Execution Time Comparison')
ax1.legend()

# Plot comparisons (critical operations)
ax2.plot(input_sizes, bubble_sort_comparisons, label='Bubble Sort Comparisons', color='red', marker='o')
ax2.plot(input_sizes, quick_sort_comparisons, label='Quick Sort Comparisons', color='blue', marker='x')
ax2.set_xlabel('Input Size')
ax2.set_ylabel('Number of Comparisons')
ax2.set_title('Critical Operations Comparison')
ax2.legend()

# Show the plots
plt.tight_layout()
plt.show()
