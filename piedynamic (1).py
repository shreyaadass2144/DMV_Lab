import matplotlib.pyplot as plt
import numpy as np

# User input
num_slices = int(input("How many slices? "))
pause_time = float(input("Pause time between steps (seconds): "))

# Generate random values
values = np.random.randint(1, 10, num_slices)
labels = [f"Slice {i+1}" for i in range(num_slices)]

plt.ion()
fig, ax = plt.subplots()

for i in range(1, num_slices + 1):
    ax.clear()
    ax.set_title("Dynamic Pie Chart")
    
    # Draw pie gradually
    ax.pie(values[:i], labels=labels[:i], autopct='%1.1f%%')
    
    plt.pause(pause_time)

plt.ioff()
plt.show()