import matplotlib.pyplot as plt
import numpy as np

x_min = int(input("Enter X-axis minimum: "))
x_max = int(input("Enter X-axis maximum: "))
y_min = int(input("Enter Y-axis minimum: "))
y_max = int(input("Enter Y-axis maximum: "))
steps = int(input("How many steps to animate? "))
pause_time = float(input("Pause time between steps (seconds): "))

plt.ion()
fig, ax = plt.subplots()
ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)
ax.set_aspect('equal')
ax.grid(True)

# Starting point
x_start = x_min
y_start = y_min

# Ending point
x_end = x_max
y_end = y_max

# Create arrays of points
x_values = np.linspace(x_start, x_end, steps)
y_values = np.linspace(y_start, y_end, steps)

for i in range(1, steps + 1):
    ax.clear()
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    ax.set_aspect('equal')
    ax.grid(True)

    # Draw line progressively
    ax.plot(x_values[:i], y_values[:i], color='blue')

    plt.pause(pause_time)

plt.ioff()
plt.show()

