import random
import matplotlib.pyplot as plt

# Parameters for the beta distribution
alpha = 2  # Shape parameter
beta = 5   # Shape parameter

# Generate a list of random beta-distributed numbers
random_numbers = [random.betavariate(alpha, beta) for _ in range(1000)]

# Plotting the beta distribution graph
plt.figure(figsize=(10, 5))
plt.subplot(1, 2, 1)
plt.plot(random_numbers, marker='o', linestyle='None', alpha=0.5)
plt.title('Beta Distribution Graph')
plt.xlabel('Index')
plt.ylabel('Random Number')

# Creating a histogram to observe the density of the beta distribution
plt.subplot(1, 2, 2)
plt.hist(random_numbers, bins=20, density=True, color='skyblue', edgecolor='black', alpha=0.7)
plt.title('Beta Distribution Histogram')
plt.xlabel('Random Number')
plt.ylabel('Density')

# Show the plots
plt.tight_layout()
plt.show()
