import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

# Create the DataFrame
df = pd.DataFrame({
    'x': [1, 2, 22, 11, 26, 15, 25, 24, 18, 16, 19],
    'y': [7, 9, 6, 12, 15, 23, 18, 28, 30, 1, 3]
})

# Initialize random seed and centroids
np.random.seed(200)
k = 3
centroids = {i+1: [np.random.randint(0, 30), np.random.randint(0, 30)] for i in range(k)}

# Plot the initial data points and centroids
fig = plt.figure(figsize=(5, 5))
plt.scatter(df['x'], df['y'], color='k', label='Data Points')
colmap = {1: 'r', 2: 'b', 3: 'g'}
for i in centroids.keys():
    plt.scatter(*centroids[i], color=colmap[i], edgecolors='k', marker='x', s=100, label=f'Centroid {i}')
plt.xlim(0, 50)
plt.ylim(0, 50)
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.title('Initial Data Points and Centroids')
plt.show()

# Perform K-Means Clustering
kmeans = KMeans(n_clusters=3, random_state=200)
kmeans.fit(df)
labels = kmeans.predict(df)
centroids = kmeans.cluster_centers_

# Plot the data points with cluster labels and final centroids
fig = plt.figure(figsize=(5, 5))
colors = ['r', 'b', 'g']
for i in range(k):
    points = df[labels == i]
    plt.scatter(points['x'], points['y'], color=colors[i], label=f'Cluster {i+1}')
plt.scatter(centroids[:, 0], centroids[:, 1], color='k', marker='x', s=100, label='Centroids')
plt.xlim(0, 50)
plt.ylim(0, 50)
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.title('Data Points with Cluster Labels and Centroids')
plt.show()
