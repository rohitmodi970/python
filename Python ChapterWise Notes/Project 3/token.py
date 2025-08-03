import seaborn as sns
import pandas as pd


def count_frequency(tokens):
    frequency = {}
    for token in tokens:
        if token in frequency:
            frequency[token] += 1
        else:
            frequency[token] = 1
    return frequency



text = input("Enter a text string: ")

tokens = text.split()

frequency = count_frequency(tokens)

for token, count in frequency.items():
    print(f"{token}::{count}")
import matplotlib.pyplot as plt

    
words = list(frequency.keys())
counts = list(frequency.values())

   
df = pd.DataFrame({'Word': words, 'Count': counts})

heatmap_data = df.pivot("Word", "Count", "Count")

    
plt.figure(figsize=(10, 8))
sns.heatmap(heatmap_data, annot=True, fmt="d", cmap="YlGnBu")
plt.title("Word Frequency Heatmap")
plt.show()