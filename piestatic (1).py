import matplotlib.pyplot as plt
import numpy as np

# User input
num_slices = int(input("How many slices? "))

# Generate random values
values = np.random.randint(1, 10, num_slices)
labels = [f"Slice {i+1}" for i in range(num_slices)]

plt.figure()
plt.title("Static Pie Chart")

plt.pie(values, labels=labels, autopct='%1.1f%%')

plt.show()
