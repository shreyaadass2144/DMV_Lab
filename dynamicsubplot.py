import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import math

# Sample dataset
data = {
    'Subjects': ['Math', 'Physics', 'Chemistry', 'Biology', 'English'],
    'Marks': [85, 78, 92, 74, 88]
}
df = pd.DataFrame(data)

# Define number of plots you want
plots = ['bar', 'line', 'pie', 'hist', 'step']   # You can add/remove dynamically
n = len(plots)

# Dynamic grid calculation
cols = 2
rows = math.ceil(n / cols)

fig, axes = plt.subplots(rows, cols, figsize=(10, 5 * rows))
axes = axes.flatten()  # Flatten for easy iteration

# Loop through plots
for i, plot_type in enumerate(plots):
    ax = axes[i]

    if plot_type == 'bar':
        ax.bar(df['Subjects'], df['Marks'], color='skyblue')
        ax.set_title("Bar Chart")

    elif plot_type == 'line':
        ax.plot(df['Subjects'], df['Marks'], marker='o', color='green')
        ax.set_title("Line Chart")

    elif plot_type == 'pie':
        ax.pie(df['Marks'], labels=df['Subjects'], autopct='%1.1f%%')
        ax.set_title("Pie Chart")

    elif plot_type == 'hist':
        ax.hist(df['Marks'], bins=5, color='purple', edgecolor='black')
        ax.set_title("Histogram")

    elif plot_type == 'step':
        ax.step(df['Subjects'], df['Marks'], where='mid', color='red')
        ax.set_title("Stair Plot")

# Remove empty subplots (if any)
for j in range(i + 1, len(axes)):
    fig.delaxes(axes[j])

plt.tight_layout()
plt.show()
